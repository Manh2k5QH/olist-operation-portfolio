"""Independently reconcile the commercial SQL with raw CSV decimal arithmetic."""
from pathlib import Path
from collections import defaultdict
from decimal import Decimal
import csv
import duckdb

ROOT=Path(__file__).resolve().parents[1]

def main():
    def rows(name):
        with (ROOT/'data'/name).open(encoding='utf-8-sig',newline='') as f:
            yield from csv.DictReader(f)
    orders={r['order_id']:r for r in rows('olist_orders_dataset.csv')}
    items=defaultdict(lambda:[Decimal(0),Decimal(0)])
    for r in rows('olist_order_items_dataset.csv'):
        items[r['order_id']][0]+=Decimal(r['price'])
        items[r['order_id']][1]+=Decimal(r['freight_value'])
    payments=defaultdict(lambda:Decimal(0))
    for r in rows('olist_order_payments_dataset.csv'):
        payments[r['order_id']]+=Decimal(r['payment_value'])
    expected={y:[0,0,Decimal(0),Decimal(0),Decimal(0)] for y in [2017,2018]}
    missing=defaultdict(lambda:[0,Decimal(0)])
    for oid,r in orders.items():
        date=r['order_purchase_timestamp'][:10];year=int(date[:4])
        if year in expected and f'{year}-01-01'<=date<f'{year}-07-01':
            v=expected[year];v[0]+=1;v[1]+=int(oid in items)
            if oid in items:v[2]+=items[oid][0];v[3]+=items[oid][1]
            v[4]+=payments.get(oid,Decimal(0))
        if oid in payments and oid not in items:
            v=missing[r['order_status']];v[0]+=1;v[1]+=payments[oid]
    db=duckdb.connect()
    for p in sorted((ROOT/'sql/views').glob('*.sql')):db.execute(p.read_text(encoding='utf-8'))
    statements=db.extract_statements((ROOT/'sql/analysis/07_actual_commercial_controls.sql').read_text())
    assert len(statements)==2
    result=db.execute(statements[0]).fetchall()
    assert len(result)==2
    for row in result:
        year,created,item_count,gmv,freight,paid,aov,share=row
        assert [created,item_count,gmv,freight,paid]==expected[year],(year,row,expected[year])
        assert abs(aov-float(gmv/item_count))<1e-10
        assert abs(share-float(freight/(gmv+freight)))<1e-12
    result=db.execute(statements[1]).fetchall()
    assert {s:[n,a] for s,n,a in result}==dict(missing)
    assert sum(n for _,n,_ in result)==775
    assert sum(a for _,_,a in result)==Decimal('162591.95')
    assert sum(payments.values())-sum(sum(v) for v in items.values())==Decimal('165318.88')
    print('PASS: H1 counts/amounts/AOV/weighted freight and missing-item statuses independently match raw CSV decimals; net gap BRL 165318.88')

if __name__=='__main__':main()
