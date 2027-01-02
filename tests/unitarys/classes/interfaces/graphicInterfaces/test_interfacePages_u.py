"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.graphicInterfaces.interfacePages import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testHome import *

class Test_interfacePages_u(CommonClassTests_u, HomeTests, unittest.TestCase):
    """
        testing class of the InterfacePages

            heritage:
                CommonClassTests_u
                HomeTests

            test list (in addition to the inherited tests):
                creation
                start
                form
                group added by a system
    """

    coreClass = InterfacePages

    def setUp(self):
        HomeTests.setUp(self)
        self.instance = InterfacePages(id=1, readOnly=False)

    def test_creation(self):
        assert (self.instance.isConform, self.instance.get_page_methods(), self.instance.get_page_state("a"), self.instance.get_replacement_page("a")) == (True, {}, [], "")

        with self.assertRaises(TypeError):
            InterfacePages(id="1")

    def test_start(self):
        assert self.instance.start(None) == InterfacePages().start(self.home) == False
        assert self.instance.get_application() is None
        assert self.instance.start(self.home) == True
        assert self.instance.get_application() is self.home

    def test_form(self):
        home = self.open_home()
        assert self.instance.start(home) == True
        form = self.instance.create_form("form", "Title")
        self.instance.add_text_field(form, "first", "First", "a" * 300)
        chosen = []
        self.instance.add_choice_field(form, "second", "Second", "a", {"a": "A", "b": "B"}, chosen.append)
        home.get_window().add_page_element("settings", form)
        home.show_page("settings")
        home.get_window().add_page_element("home", self.instance.create_form("other", ""))
        assert list(form.get_elements()) == ["firstText", "first", "secondText", "second"]
        form.get_element("second").choose_value("b")
        assert chosen == ["b"]

        # a text written and not saved comes back in the next form
        self.instance._writtenTexts["first"] = "written"
        form = self.instance.create_form("form2", "")
        self.instance.add_text_field(form, "first", "First", "saved")
        assert form.get_element("first").inputValue == "written"
        self.instance.forget_written_texts()
        assert self.instance._writtenTexts == {}

    def test_group_of_a_system(self):
        class LightPages(InterfacePages):
            def get_page_methods(self):
                return {"lights": lambda: None}

        pages = LightPages(readOnly=False)
        self.open_home()
        groups = self.home.get_pages_groups()
        self.home.get_pages_groups = lambda: [*groups, pages]
        assert self.home.get_page_group("lights") is pages
        assert self.home.get_page_group("home") is None
        assert "lights" in self.home.get_page_methods()
        assert self.home.get_page_state("lights") == []
