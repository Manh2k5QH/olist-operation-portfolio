"""Render actual-data commercial commentary charts from the governed CSV outputs."""
from pathlib import Path
from decimal import Decimal
import csv
from PIL import Image, ImageDraw, ImageFont

ROOT=Path(__file__).resolve().parents[1]
INK,MUTED,ACCENT,PAPER,RULE='#20353B','#52676D','#198C8C','#FFFFFF','#DAE2E3'
W,H=1440,820

def font(size,bold=False):
    names=[f'C:/Windows/Fonts/{"segoeuib" if bold else "segoeui"}.ttf',
           'DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf']
    for name in names:
        try:return ImageFont.truetype(name,size)
        except OSError:pass
    return ImageFont.load_default(size=size)

def read(name):
    with (ROOT/'evidence'/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))

def canvas(title,subtitle):
    im=Image.new('RGB',(W,H),PAPER);d=ImageDraw.Draw(im)
    d.text((64,35),'OLIST  /  ACTUAL COMMERCIAL PERFORMANCE',font=font(15,True),fill=MUTED)
    d.text((64,75),title,font=font(34,True),fill=INK)
    d.text((64,130),subtitle,font=font(19),fill=MUTED)
    return im,d

def main():
    rows=read('07_actual_commercial_controls_q01.csv')
    assert [r['purchase_year'] for r in rows]==['2017','2018']
    im,d=canvas('More item orders, lower average order value',
               'January–June actuals in each year; all created statuses; amounts in BRL')
    for x,key,title,limit,ticks,scale in [
        (80,'item_gmv','Item merchandise value',6000000,[0,2000000,4000000,6000000],1000000),
        (790,'item_orders','Orders with item rows',45000,[0,15000,30000,45000],1000)]:
        d.text((x,195),title,font=font(24,True),fill=INK)
        left,base,high=x+95,575,270
        for tick in ticks:
            y=base-int(tick/limit*high)
            d.line((left,y,left+460,y),fill=RULE,width=1)
            label=f'{tick/scale:g}'+('M' if scale==1000000 else 'K')
            d.text((x+10,y-10),label,font=font(17),fill=MUTED)
        for j,r in enumerate(rows):
            value=float(r[key]);bx=left+65+j*220;top=base-int(value/limit*high)
            d.rectangle((bx,top,bx+120,base),fill=ACCENT if j else '#87999D')
            label=f'{value:,.0f}' if key=='item_orders' else f'R${value/1e6:.2f}M'
            d.text((bx+60,top-32),label,font=font(21,True),fill=INK,anchor='mt')
            d.text((bx+60,base+16),r['purchase_year'],font=font(21),fill=INK,anchor='mt')
        growth=(float(rows[1][key])/float(rows[0][key])-1)*100
        d.text((left,640),f'Change: +{growth:.2f}%',font=font(22,True),fill=ACCENT)
    a,b=[float(r['item_order_aov']) for r in rows]
    d.text((64,715),f'Item-order AOV: R${a:.2f} → R${b:.2f} ({(b/a-1)*100:+.2f}%). '
           'Growth in GMV alone does not establish profit.',font=font(21),fill=INK)
    d.text((64,770),'Source: 07_actual_commercial_controls_q01.csv · Purchase-date attribution; no budget or cash-flow claim.',font=font(16),fill=MUTED)
    im.save(ROOT/'images/chart-commercial-h1.png')

    rows=read('01_control_totals_q07.csv')
    by={r['reconciliation_group']:r for r in rows}
    net=sum(Decimal(r['difference']) for r in rows)
    im,d=canvas('Where the payment reconciliation gap sits',
               f'Payments − (item price + customer freight) = R${net:,.2f} · Full historical snapshot')
    labels=[('payment_without_items','Payment without items'),('payment_higher','Payment higher'),
            ('payment_lower','Payment lower'),('items_without_payment','Items without payment')]
    x0,x1=455,1235;lo,hi=-12000,180000
    pos=lambda v:int(x0+(v-lo)/(hi-lo)*(x1-x0))
    for tick in [0,50000,100000,150000]:
        x=pos(tick);d.line((x,245,x,625),fill=RULE,width=1)
        d.text((x,645),f'{tick/1000:.0f}K',font=font(18),fill=MUTED,anchor='mt')
    d.text((70,208),'OBSERVED GROUP',font=font(15,True),fill=MUTED)
    d.text((1225,208),'PAYMENT − ITEM/FREIGHT',font=font(15,True),fill=MUTED,anchor='rt')
    for i,(key,label) in enumerate(labels):
        row=by[key];value=Decimal(row['difference']);y=275+i*90
        d.text((70,y-8),label,font=font(23,True),fill=INK)
        d.text((70,y+24),f'{int(row["orders"]):,} orders',font=font(18),fill=MUTED)
        a,b=sorted([pos(0),pos(float(value))])
        d.rectangle((a,y,b,y+29),fill=ACCENT if i==0 else '#87999D')
        d.text((pos(float(value))+12,y+7),f'{value:+,.2f}',font=font(19,True),fill=INK,anchor='lm')
    d.text((800,688),'Reconciliation difference · BRL (zero reference)',font=font(19),fill=MUTED,anchor='mt')
    d.text((64,735),'98,089 orders match. Differences do not identify fees, refunds, realized revenue or settlement timing.',font=font(20),fill=INK)
    d.text((64,780),'Source: 01_control_totals_q07.csv · Both sources aggregated per order before comparison.',font=font(16),fill=MUTED)
    im.save(ROOT/'images/chart-payment-reconciliation.png')
    print('Rendered 2 charts from governed actual-data outputs')

if __name__=='__main__':main()
