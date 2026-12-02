"""Regression checks for exported labels, routing and editable-source parity."""
import json
import unittest
import xml.etree.ElementTree as ET
import tempfile
import copy
import sys
from unittest.mock import patch
from pathlib import Path
sys.dont_write_bytecode = True
import render_diagrams as renderer


class DiagramRegression(unittest.TestCase):
    def test_every_label_survives_all_exports(self):
        fixture = {
            'slug': 'fixture', 'title': 'Fixture', 'subtitle': 'Labels survive',
            'note': 'Fixture only', 'legend': 'Solid: data flow',
            'nodes': [
                {'id': 'a', 'title': 'Source', 'sub': ['Raw rows'], 'box': [32, 144, 200, 88]},
                {'id': 'b', 'title': 'Target', 'sub': ['Order grain'], 'box': [496, 144, 200, 88]},
            ],
            'edges': [{'from': 'a', 'to': 'b', 'label': 'ORDER GRAIN',
                       'label_at': [364, 170], 'points': [[232, 188], [496, 188]]}],
        }
        svg = renderer.svg_document(fixture)
        self.assertIn('ORDER GRAIN', svg)
        xml = renderer.drawio_document(fixture)
        self.assertIn('ORDER GRAIN', xml)
        self.assertEqual(len(ET.fromstring(xml).findall('.//mxCell[@edge="1"]')), 1)
        with tempfile.TemporaryDirectory() as folder:
            with patch.object(renderer.ImageDraw.ImageDraw, 'text', autospec=True) as text:
                renderer.rasterize(fixture, Path(folder) / 'fixture.png')
            self.assertIn('ORDER GRAIN', [call.args[2] for call in text.call_args_list])

    def test_repository_routes_and_labels(self):
        diagrams = json.loads(Path(renderer.SOURCE).read_text(encoding='utf-8'))
        for diagram in diagrams:
            with self.subTest(diagram=diagram['slug']):
                renderer.validate(diagram)
                svg = renderer.svg_document(diagram)
                xml = renderer.drawio_document(diagram)
                for edge in diagram['edges']:
                    if edge.get('label'):
                        self.assertIn(edge['label'], svg)
                        self.assertIn(edge['label'].replace('&', '&amp;'), xml)

    def test_bad_geometry_is_rejected(self):
        diagrams = json.loads(Path(renderer.SOURCE).read_text(encoding='utf-8'))
        shared = copy.deepcopy(diagrams[0])
        shared['edges'].append(copy.deepcopy(shared['edges'][0]))
        with self.assertRaisesRegex(AssertionError, 'shared port'):
            renderer.validate(shared)
        diagonal = copy.deepcopy(diagrams[0])
        diagonal['edges'][0]['points'][1][1] += 4
        with self.assertRaisesRegex(AssertionError, 'diagonal'):
            renderer.validate(diagonal)


if __name__ == '__main__':
    unittest.main()
