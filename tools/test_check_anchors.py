"""Regression tests for local links, independent of the lesson generator."""
import tempfile
import unittest
from pathlib import Path

from tools.check_anchors import check


class CourseLinks(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.course = self.root / "courses" / "controle"
        self.course.mkdir(parents=True)
        (self.root / "index.html").write_text('<a href="/courses/controle/">Curso</a>')
        (self.course / "index.html").write_text('<h1 id="ações">Ações</h1>')
        self.lesson = self.course / "aula-33.html"

    def problems(self, markup):
        self.lesson.write_text(markup)
        return check(self.root)[1]

    def test_missing_block_on_legacy_page(self):
        href = "index.html#bloco-vii"
        self.assertEqual(self.problems(f'<a href="{href}">Próximo bloco</a>'),
                         [(self.lesson.relative_to(self.root), "anchor", href)])

    def test_data_id_and_script_are_not_destinations(self):
        errors = self.problems("""<p data-id="absent"></p>
            <script>const html = '<a id="absent" href="unbuilt.html">';</script>
            <!-- <a id="absent" href="other.html"> -->
            <a href='#absent'>ver</a><a href='old.html?view=1#part'>ler</a>""")
        self.assertEqual([kind for _, kind, _ in errors], ["anchor", "page"])

    def test_resolve_root_relative_query_and_encoded_fragment(self):
        self.assertFalse(self.problems("""
            <a href="/courses/controle/#a%C3%A7%C3%B5es">Índice</a>
            <a name="a"></a><a href="?u=1#a">Voltar</a>
            <a href="index.html?u=1#ações">Ações</a>
            <a href="https://example.org/other.html#outside">Externo</a>"""))
