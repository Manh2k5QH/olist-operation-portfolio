"""Render three diagrams from one governed JSON source to HTML, draw.io and PNG.

No auto-router: explicit orthogonal routes are reviewed with their labels. The
PNG uses the same boxes, paths, fonts and label coordinates as the inline SVG.
"""
from pathlib import Path
import html
import json
import math
import textwrap
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
SOURCE = Path(__file__).with_name('diagram-source.json')
W, H, SCALE = 960, 680, 2
PAPER, INK, MUTED, ACCENT, RULE = '#F5F7F8', '#20343C', '#526B75', '#FFC928', '#8B9CA3'
FONT = Path('C:/Windows/Fonts')


def validate(diagram):
    nodes = {n['id']: n for n in diagram['nodes']}
    assert len(nodes) == len(diagram['nodes']) <= 9
    assert len(diagram['edges']) <= 12
    segments = []
    ports = []
    for edge in diagram['edges']:
        assert edge['from'] in nodes and edge['to'] in nodes
        points = edge['points']
        assert len(edge.get('label', '')) <= 14
        for endpoint, key in [(points[0], edge['from']), (points[-1], edge['to'])]:
            x, y, w, h = nodes[key]['box']
            px, py = endpoint
            if nodes[key].get('shape') == 'decision':
                assert abs(abs(px-x-w/2)/(w/2)+abs(py-y-h/2)/(h/2)-1) < 0.001, (key, endpoint)
            else:
                assert (px in (x, x+w) and y+8 <= py <= y+h-8) or (py in (y, y+h) and x+8 <= px <= x+w-8), (key, endpoint)
            for old_key, old in ports:
                if old_key == key:
                    assert math.dist(endpoint, old) >= 12, ('shared port', key)
            ports.append((key, endpoint))
        for a, b in zip(points, points[1:]):
            assert a[0] == b[0] or a[1] == b[1], ('diagonal', a, b)
            assert a != b
            for node in nodes.values():
                if node['id'] in (edge['from'],edge['to']):
                    continue
                x, y, w, h = node['box']
                if a[0] == b[0]:
                    assert not (x < a[0] < x+w and max(min(a[1], b[1]), y) < min(max(a[1], b[1]), y+h)), ('node transit', node['id'])
                else:
                    assert not (y < a[1] < y+h and max(min(a[0], b[0]), x) < min(max(a[0], b[0]), x+w)), ('node transit', node['id'])
            for c, d in segments:
                if a[0] == b[0] == c[0] == d[0]:
                    assert max(min(a[1],b[1]),min(c[1],d[1])) >= min(max(a[1],b[1]),max(c[1],d[1])), 'shared vertical route'
                if a[1] == b[1] == c[1] == d[1]:
                    assert max(min(a[0],b[0]),min(c[0],d[0])) >= min(max(a[0],b[0]),max(c[0],d[0])), 'shared horizontal route'
                if a[0] == b[0] and c[1] == d[1]:
                    assert not (min(c[0],d[0]) < a[0] < max(c[0],d[0]) and min(a[1],b[1]) < c[1] < max(a[1],b[1])), 'unbridged crossing'
                if a[1] == b[1] and c[0] == d[0]:
                    assert not (min(a[0],b[0]) < c[0] < max(a[0],b[0]) and min(c[1],d[1]) < a[1] < max(c[1],d[1])), 'unbridged crossing'
            segments.append((a,b))
        if edge.get('label'):
            lx,ly=edge['label_at']; half=(len(edge['label'])*7.4+12)/2
            for node in nodes.values():
                x,y,w,h=node['box']
                assert not (lx-half < x+w and lx+half > x and ly-8 < y+h and ly+8 > y), ('label clips node', edge['label'])


def rounded_path(points, radius=8):
    """SVG path plus matching sampled path for offline raster export."""
    commands = [f'M {points[0][0]} {points[0][1]}']
    sampled = [tuple(points[0])]
    for i in range(1, len(points)-1):
        a, b, c = points[i-1:i+2]
        r = min(radius, math.dist(a,b)/2, math.dist(b,c)/2)
        entry = tuple(b[j] + (a[j]-b[j]) / math.dist(a,b) * r for j in (0,1))
        leave = tuple(b[j] + (c[j]-b[j]) / math.dist(b,c) * r for j in (0,1))
        commands.append(f'L {entry[0]:g} {entry[1]:g} Q {b[0]} {b[1]} {leave[0]:g} {leave[1]:g}')
        sampled.append(entry)
        for k in range(1,9):
            t = k/8
            sampled.append(tuple((1-t)**2*entry[j] + 2*(1-t)*t*b[j] + t*t*leave[j] for j in (0,1)))
    commands.append(f'L {points[-1][0]} {points[-1][1]}')
    sampled.append(tuple(points[-1]))
    return ' '.join(commands), sampled


def node_style(node):
    kind = node.get('kind')
    return (INK, '#FFFFFF') if kind == 'dark' else ((ACCENT, INK) if kind == 'focal' else ('#FFFFFF', INK))


def text_rows(diagram):
    yield diagram['title'], 32, 54, 30, 'title', INK, 'start'
    yield diagram['subtitle'], 32, 90, 16, 'body', MUTED, 'start'
    for node in diagram['nodes']:
        x,y,w,h = node['box']
        _, ink = node_style(node)
        title_y = y+h/2-6 if node.get('shape') == 'decision' else y+30
        yield node['title'], x+w/2, title_y, 18, 'bold', ink, 'middle'
        for i,line in enumerate(node['sub']):
            yield line, x+w/2, title_y+26+i*20, 14, 'body', ink, 'middle'
    for edge in diagram['edges']:
        if edge.get('label'):
            x,y = edge['label_at']
            yield edge['label'], x,y+4, 12, 'mono', INK, 'middle'
    yield diagram['legend'], 32, 584, 13, 'body', MUTED, 'start'
    for i,line in enumerate(textwrap.wrap(diagram['note'], width=105)):
        yield line, 32, 620+i*20, 14, 'body', MUTED, 'start'


def svg_document(diagram):
    slug = diagram['slug']
    esc = html.escape
    chunks = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="{slug}-title {slug}-desc">',
              f'<title id="{slug}-title">{esc(diagram["title"])}</title>',
              f'<desc id="{slug}-desc">{esc(diagram["note"])}</desc>',
              f'<defs><marker id="{slug}-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 Z" fill="{MUTED}"/></marker></defs>',
              f'<rect width="{W}" height="{H}" fill="{PAPER}"/>',
              f'<line x1="32" y1="110" x2="928" y2="110" stroke="{ACCENT}" stroke-width="3"/>']
    for edge in diagram['edges']:
        path,_ = rounded_path(edge['points'])
        dash = ' stroke-dasharray="5 4"' if edge.get('dashed') else ''
        marker = f' marker-end="url(#{slug}-arrow)"' if edge.get('arrow',True) else ''
        chunks.append(f'<path d="{path}" fill="none" stroke="{MUTED}" stroke-width="1.6"{dash}{marker}/>')
    for edge in diagram['edges']:
        if edge.get('label'):
            x,y = edge['label_at']; width = len(edge['label'])*7.4+12
            chunks.append(f'<rect x="{x-width/2:g}" y="{y-8}" width="{width:g}" height="16" fill="{PAPER}"/>')
    for node in diagram['nodes']:
        x,y,w,h = node['box']; fill,_ = node_style(node)
        dash = ' stroke-dasharray="5 4"' if node.get('kind') == 'optional' else ''
        if node.get('shape') == 'decision':
            chunks.append(f'<polygon points="{x+w/2},{y} {x+w},{y+h/2} {x+w/2},{y+h} {x},{y+h/2}" fill="{fill}" stroke="{RULE}"/>')
        else:
            chunks.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{RULE}"{dash}/>')
    for value,x,y,size,role,ink,anchor in text_rows(diagram):
        family = 'Georgia, serif' if role == 'title' else ('Consolas, monospace' if role == 'mono' else 'Segoe UI, sans-serif')
        weight = '600' if role == 'bold' else '400'
        chunks.append(f'<text x="{x:g}" y="{y:g}" font-family="{family}" font-size="{size}" font-weight="{weight}" fill="{ink}" text-anchor="{anchor}">{esc(value)}</text>')
    chunks.append('</svg>')
    return '\n'.join(chunks)


def html_document(diagram):
    return ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{html.escape(diagram["title"])}</title>'
            '<style>body{margin:0;background:'+PAPER+'}.diagram-container{width:100%;overflow-x:auto}'
            f'svg{{width:100%;min-width:{W}px;display:block}}'
            '@media print{.diagram-container{overflow-x:visible}svg{min-width:0}}</style>'
            '</head><body><main><div class="diagram-container">'+svg_document(diagram)+'</div></main></body></html>')


def drawio_document(diagram):
    root = ET.Element('mxfile', {'host':'app.diagrams.net'})
    page = ET.SubElement(root,'diagram',{'name':diagram['title']})
    graph = ET.SubElement(page,'mxGraphModel',{'adaptiveColors':'auto','pageWidth':str(W),'pageHeight':str(H),'background':PAPER})
    cells = ET.SubElement(graph,'root')
    ET.SubElement(cells,'mxCell',{'id':'0'})
    ET.SubElement(cells,'mxCell',{'id':'1','parent':'0'})
    def cell(key,value,style,x,y,w,h):
        c = ET.SubElement(cells,'mxCell',{'id':key,'value':value,'style':style+';html=1','vertex':'1','parent':'1'})
        ET.SubElement(c,'mxGeometry',{'x':str(x),'y':str(y),'width':str(w),'height':str(h),'as':'geometry'})
    for node in diagram['nodes']:
        x,y,w,h = node['box']; fill,ink = node_style(node)
        value = '<b>'+html.escape(node['title'])+'</b><br><span style="font-size:14px">'+'<br>'.join(html.escape(s) for s in node['sub'])+'</span>'
        style = f'rounded=1;arcSize=8;whiteSpace=wrap;align=center;verticalAlign=middle;fontFamily=Segoe UI;fontSize=18;fillColor={fill};fontColor={ink};strokeColor={RULE}'
        if node.get('shape') == 'decision': style += ';shape=rhombus'
        if node.get('kind') == 'optional': style += ';dashed=1'
        cell(node['id'], value, style, x,y,w,h)
    nodes = {n['id']:n for n in diagram['nodes']}
    for i,edge in enumerate(diagram['edges']):
        a,b = nodes[edge['from']]['box'], nodes[edge['to']]['box']
        first,last = edge['points'][0], edge['points'][-1]
        style = f'edgeStyle=orthogonalEdgeStyle;rounded=1;html=1;strokeColor={MUTED};strokeWidth=1.6;endArrow='+('block' if edge.get('arrow',True) else 'none')
        style += f';exitX={(first[0]-a[0])/a[2]:g};exitY={(first[1]-a[1])/a[3]:g};entryX={(last[0]-b[0])/b[2]:g};entryY={(last[1]-b[1])/b[3]:g};exitPerimeter=0;entryPerimeter=0'
        if edge.get('dashed'): style += ';dashed=1'
        c = ET.SubElement(cells,'mxCell',{'id':f'edge{i}','value':'','style':style,'edge':'1','parent':'1','source':edge['from'],'target':edge['to']})
        geometry = ET.SubElement(c,'mxGeometry',{'relative':'1','as':'geometry'})
        if len(edge['points']) > 2:
            array = ET.SubElement(geometry,'Array',{'as':'points'})
            for px,py in edge['points'][1:-1]: ET.SubElement(array,'mxPoint',{'x':str(px),'y':str(py)})
        if edge.get('label'):
            x,y=edge['label_at']; width=len(edge['label'])*7.4+12
            cell(f'label{i}',edge['label'],f'text;align=center;fontFamily=Consolas;fontSize=12;fillColor={PAPER};fontColor={INK};strokeColor=none',x-width/2,y-8,width,16)
    cell('title',diagram['title'],f'text;align=left;fontFamily=Georgia;fontSize=30;fontColor={INK};strokeColor=none;fillColor=none',32,18,896,44)
    cell('subtitle',diagram['subtitle'],f'text;align=left;fontFamily=Segoe UI;fontSize=16;fontColor={MUTED};strokeColor=none;fillColor=none',32,66,896,28)
    cell('rule','',f'fillColor={ACCENT};strokeColor=none',32,108,896,3)
    cell('legend',diagram['legend'],f'text;align=left;fontFamily=Segoe UI;fontSize=13;fontColor={MUTED};strokeColor=none;fillColor=none',32,566,896,24)
    cell('note',diagram['note'],f'text;whiteSpace=wrap;align=left;fontFamily=Segoe UI;fontSize=14;fontColor={MUTED};strokeColor=none;fillColor=none',32,600,896,60)
    return ET.tostring(root,encoding='unicode')


def rasterize(diagram, path):
    image = Image.new('RGB',(W*SCALE,H*SCALE),PAPER)
    draw = ImageDraw.Draw(image)
    draw.line((32*SCALE,110*SCALE,928*SCALE,110*SCALE), fill=ACCENT,width=3*SCALE)
    for edge in diagram['edges']:
        _,points = rounded_path(edge['points'])
        if edge.get('dashed'):
            # Dash distance follows the entire path, including rounded corners.
            distance=0
            for a,b in zip(points,points[1:]):
                length=math.dist(a,b)
                count=max(1,math.ceil(length*SCALE))
                for k in range(count):
                    if (distance+length*k/count)%9 < 5:
                        t=k/count; u=(k+1)/count
                        draw.line([tuple(int((a[j]+(b[j]-a[j])*t)*SCALE) for j in (0,1)),tuple(int((a[j]+(b[j]-a[j])*u)*SCALE) for j in (0,1))],fill=MUTED,width=3)
                distance+=length
        else: draw.line([(round(x*SCALE),round(y*SCALE)) for x,y in points],fill=MUTED,width=3,joint='curve')
        if edge.get('arrow',True):
            tip,tail = points[-1],points[-2]
            angle = math.atan2(tip[1]-tail[1],tip[0]-tail[0])
            poly=[tip]+[(tip[0]-9*math.cos(angle+sign*.45),tip[1]-9*math.sin(angle+sign*.45)) for sign in (-1,1)]
            draw.polygon([(round(x*SCALE),round(y*SCALE)) for x,y in poly],fill=MUTED)
    for edge in diagram['edges']:
        if edge.get('label'):
            x,y=edge['label_at']; width=len(edge['label'])*7.4+12
            draw.rectangle(((x-width/2)*SCALE,(y-8)*SCALE,(x+width/2)*SCALE,(y+8)*SCALE),fill=PAPER)
    for node in diagram['nodes']:
        x,y,w,h = node['box']; fill,_ = node_style(node)
        if node.get('shape') == 'decision':
            draw.polygon([((x+w/2)*SCALE,y*SCALE),((x+w)*SCALE,(y+h/2)*SCALE),((x+w/2)*SCALE,(y+h)*SCALE),(x*SCALE,(y+h/2)*SCALE)],fill=fill,outline=RULE,width=SCALE)
        else:
            draw.rounded_rectangle((x*SCALE,y*SCALE,(x+w)*SCALE,(y+h)*SCALE),radius=6*SCALE,fill=fill,outline=RULE,width=SCALE)
        # Optionality is always also stated in node text; no color-only meaning.
    files={'title':'georgia.ttf','bold':'segoeuib.ttf','body':'segoeui.ttf','mono':'consola.ttf'}
    for value,x,y,size,role,ink,anchor in text_rows(diagram):
        font=ImageFont.truetype(str(FONT/files[role]),size*SCALE)
        draw.text((round(x*SCALE),round(y*SCALE)),value,font=font,fill=ink,anchor='ms' if anchor=='middle' else 'ls')
    image.save(path)


def render(diagram):
    validate(diagram)
    folder=SOURCE.parent
    (folder/(diagram['slug']+'.html')).write_text(html_document(diagram),encoding='utf-8')
    (folder/(diagram['slug']+'.drawio')).write_text(drawio_document(diagram),encoding='utf-8')
    rasterize(diagram, ROOT/'images'/('diagram-'+diagram['slug']+'.png'))


if __name__ == '__main__':
    for diagram in json.loads(SOURCE.read_text(encoding='utf-8-sig')):
        render(diagram)
        print('Rendered',diagram['slug'])
