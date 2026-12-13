"""Test XML plugin."""
import unittest

from pyspelling.filters import SourceText
from pyspelling.filters.html import HtmlFilter
from pyspelling.filters.xml import XmlFilter
from .. import util


class TestXMLNamespaceNoDefault(util.PluginTestCase):
    """Test XML plugin namespaces without a default namespace."""

    def setup_fs(self):
        """Setup file system."""

        config = self.dedent(
            """
            matrix:
            - name: xml
              sources:
              - '{}/**/*.txt'
              aspell:
                lang: en
                d: en_US
              hunspell:
                d: en_US
              pipeline:
              - pyspelling.filters.xml:
                  namespaces:
                    foo: http://me.com/namespaces/foofoo
                    bar: http://me.com/namespaces/foobar
                  ignores:
                  - 'foo|title'
                  - 'bar|*'
                  - '|head'
                  - '*|e2'
                  - 'e3'
            """
        ).format(self.tempdir)
        self.mktemp('.xml.yml', config, 'utf-8')

    def test_xml_namespace_no_default(self):
        """Test XML namespace with no default."""

        template = self.dedent(
            """
            <?xml version="1.0" encoding="UTF-8"?>
            <tag>
              <head>aaaa
              </head>
              <foo:other xmlns:foo="http://me.com/namespaces/foofoo"
                     xmlns:bar="http://me.com/namespaces/foobar">
              <foo:head>
                <foo:title>bbbb</foo:title>
                <bar:title>cccc</bar:title>
              </foo:head>
              <body>
                <foo:e1>dddd</foo:e1>
                <bar:e1>eeee</bar:e1>
                <e1>ffff</e1>
                <foo:e2>gggg</foo:e2>
                <bar:e2>hhhh</bar:e2>
                <e2>iiii</e2>
                <foo:e3>jjjj</foo:e3>
                <bar:e3>kkkk</bar:e3>
                <e3>llll</e3>
              </body>
              </foo:other>
            </tag>
            """
        )

        self.mktemp('test.txt', template, 'utf-8')
        self.assert_spellcheck('.xml.yml', ['dddd', 'ffff'])


class TestXMLRoot(util.PluginTestCase):
    """Test XML plugin namespaces without a default namespace."""

    def setup_fs(self):
        """Setup file system."""

        config = self.dedent(
            """
            matrix:
            - name: xml
              sources:
              - '{}/**/*.txt'
              aspell:
                lang: en
                d: en_US
              hunspell:
                d: en_US
              pipeline:
              - pyspelling.filters.xml:
                  namespaces:
                    foo: http://me.com/namespaces/foofoo
                    bar: http://me.com/namespaces/foobar
                  ignores:
                  - ':root > head'
            """
        ).format(self.tempdir)
        self.mktemp('.xml.yml', config, 'utf-8')

    def test_xml_namespace_no_default(self):
        """Test XML namespace with no default."""

        template = self.dedent(
            """
            <?xml version="1.0" encoding="UTF-8"?>
            <tag>
              <head>aaaa
              </head>
              <foo:other xmlns:foo="http://me.com/namespaces/foofoo"
                     xmlns:bar="http://me.com/namespaces/foobar">
              <foo:head>
                <foo:title>bbbb</foo:title>
                <bar:title>cccc</bar:title>
              </foo:head>
              <body>
                <foo:e1>dddd</foo:e1>
                <bar:e1>eeee</bar:e1>
                <e1>ffff</e1>
                <foo:e2>gggg</foo:e2>
                <bar:e2>hhhh</bar:e2>
                <e2>iiii</e2>
                <foo:e3>jjjj</foo:e3>
                <bar:e3>kkkk</bar:e3>
                <e3>llll</e3>
              </body>
              </foo:other>
            </tag>
            """
        )

        self.mktemp('test.txt', template, 'utf-8')
        self.assert_spellcheck(
            '.xml.yml',
            ['bbbb', 'cccc', 'dddd', 'eeee', 'ffff', 'gggg', 'hhhh', 'iiii', 'jjjj', 'kkkk', 'llll']
        )


class TestXMLNamespace(util.PluginTestCase):
    """Test XML plugin namespaces."""

    def setup_fs(self):
        """Setup file system."""

        config = self.dedent(
            """
            matrix:
            - name: xml
              sources:
              - '{}/**/*.txt'
              aspell:
                lang: en
                d: en_US
              hunspell:
                d: en_US
              pipeline:
              - pyspelling.filters.xml:
                  namespaces:
                    "": http://me.com/namespaces/barbar
                    foo: http://me.com/namespaces/foofoo
                    bar: http://me.com/namespaces/foobar
                  ignores:
                  - 'foo|title'
                  - 'bar|*'
                  - '|head'
                  - '*|e2'
                  - e3
            """
        ).format(self.tempdir)
        self.mktemp('.xml.yml', config, 'utf-8')

    def test_xml_namespace(self):
        """Test XML namespace with no default."""

        template = self.dedent(
            """
            <?xml version="1.0" encoding="UTF-8"?>
            <tag xmlns="http://me.com/namespaces/barbar">
              <head>aaaa
              </head>
              <foo:other xmlns:foo="http://me.com/namespaces/foofoo"
                     xmlns:bar="http://me.com/namespaces/foobar">
              <foo:head>
                <foo:title>bbbb</foo:title>
                <bar:title>cccc</bar:title>
              </foo:head>
              <body>
                <foo:e1>dddd</foo:e1>
                <bar:e1>eeee</bar:e1>
                <e1>ffff</e1>
                <foo:e2>gggg</foo:e2>
                <bar:e2>hhhh</bar:e2>
                <e2>iiii</e2>
                <foo:e3>jjjj</foo:e3>
                <bar:e3>kkkk</bar:e3>
                <e3>llll</e3>
              </body>
              </foo:other>
            </tag>
            """
        )

        self.mktemp('test.txt', template, 'utf-8')
        self.assert_spellcheck('.xml.yml', ['aaaa', 'dddd', 'ffff', 'jjjj'])


class TestXMLCaptureTrailingText(unittest.TestCase):
    """Test capturing trailing text after non-captured child elements."""

    def test_html_default_captures_after_script_and_style(self):
        """Test default `HtmlFilter` captures text following script and style elements."""

        html = (
            '<p>First <script>var x = 1;</script> Second '
            '<script src="app.js"></script> Third '
            '<style>p { color: red; }</style> Fourth</p>'
        )
        for mode in ('html', 'html5', 'xhtml'):
            source = SourceText(html, 'test.html', 'utf-8', 'text')
            results = HtmlFilter({'mode': mode}).sfilter(source)
            self.assertEqual([r.text for r in results], ['First Second Third Fourth '])

    def test_html_custom_captures_after_uncaptured_child(self):
        """Test custom captures keep trailing text while excluding non-captured parents and empty captures."""

        source = SourceText(
            '<div>Outer <p>First <span>skipme</span> Second</p> Tail</div>',
            'test.html',
            'utf-8',
            'text',
        )
        results = HtmlFilter({'captures': ['p']}).sfilter(source)
        self.assertEqual([r.text for r in results], ['First Second '])
        self.assertEqual(HtmlFilter({'captures': []}).sfilter(source), [])

    def test_xml_captures_nested_and_comments(self):
        """Test `XmlFilter` captures trailing text after non-captured children and comments."""

        source = SourceText(
            '<root>Before <p>Alpha <skip><!-- note -->ignored</skip> Beta '
            '<inner><keep>Gamma</keep>skipped</inner> Delta</p> After</root>',
            'test.xml',
            'utf-8',
            'text',
        )
        results = XmlFilter({'captures': ['p', 'keep'], 'comments': True}).sfilter(source)
        comments = [r.text for r in results if r.category == 'xmlcomment']
        content = [r.text for r in results if r.category == 'xmlcontent']
        self.assertEqual(comments, ['note'])
        self.assertEqual(content, ['Alpha Beta Gamma Delta '])
        empty_results = XmlFilter({'captures': []}).sfilter(source)
        self.assertEqual([(r.category, r.text) for r in empty_results], [('xmlcomment', 'note')])
        self.assertEqual(XmlFilter({'captures': [], 'comments': False}).sfilter(source), [])

    def test_xml_ignores_inside_uncaptured_child_recovers_parent(self):
        """Test `XmlFilter` recovers captured parent text after an ignored element inside a non-captured child."""

        source = SourceText(
            '<root><p>Before <skip>noncap <ign>ignored</ign></skip> After</p></root>',
            'test.xml',
            'utf-8',
            'text',
        )
        results = XmlFilter({'captures': ['p'], 'ignores': ['ign']}).sfilter(source)
        self.assertEqual([r.text for r in results], ['Before After '])

    def test_xml_comments_in_last_ignored_element(self):
        """Test comments are captured in an ignored element that nothing follows."""

        source = SourceText(
            '<root>Text <ign>ignored <!-- one --><b>ignored <!-- two --></b></ign></root>',
            'test.xml',
            'utf-8',
            'text',
        )
        options = {'captures': ['*'], 'ignores': ['ign']}
        results = XmlFilter({**options, 'comments': True}).sfilter(source)
        self.assertEqual(
            [(r.category, r.text) for r in results],
            [('xmlcomment', 'one'), ('xmlcomment', 'two'), ('xmlcontent', 'Text ')]
        )
        results = XmlFilter({**options, 'comments': False}).sfilter(source)
        self.assertEqual([(r.category, r.text) for r in results], [('xmlcontent', 'Text ')])

    def test_html_dt_and_fieldset_break(self):
        """Test that `dt` and `fieldset` are treated as block elements."""

        for tag in ('dt', 'fieldset'):
            source = SourceText(f'<div>One <{tag}>Two</{tag}> Three</div>', 'test.html', 'utf-8', 'text')
            results = HtmlFilter({'mode': 'html5'}).sfilter(source)
            self.assertEqual([r.text for r in results], ['One Three ', 'Two '])
