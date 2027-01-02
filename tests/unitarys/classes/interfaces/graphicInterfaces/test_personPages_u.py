"""extra import"""
import unittest

"""core imports"""
from classes.interfaces.graphicInterfaces.personPages import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testHome import *

class Test_personPages_u(CommonClassTests_u, HomeUsersTests, unittest.TestCase):
    """
        testing class of the PersonPages, its pages are tested by the functional tests

            heritage:
                CommonClassTests_u
                HomeUsersTests

            test list (in addition to the inherited tests):
                creation
                accounts on another computer
                texts
                refused informations
    """

    coreClass = PersonPages

    def setUp(self):
        HomeUsersTests.setUp(self)
        self.instance = PersonPages(id=1, readOnly=False)

    def test_creation(self):
        assert self.instance.isConform == True
        assert set(self.instance.get_page_methods()) <= set(HOME_PAGES)
        assert isinstance(self.home.get_person_pages(), PersonPages)

        with self.assertRaises(TypeError):
            PersonPages(id="1")

    def test_accounts_on_another_computer(self):
        GraphicInterfaceApplication.create_user_identifier = lambda home: None
        assert self.instance.start(self.create_home()) == True
        assert (self.instance.get_user_manager(), self.instance.get_person_manager(), self.instance.get_own_person(), self.instance.can_change_preferences()) == (None, None, "", False)
        assert self.instance.get_replacement_page("persons") == "home"

    def test_texts(self):
        assert self.instance.start(self.home) == True
        manager = self.instance.get_person_manager()
        person = manager.create_person("Léa")
        assert self.instance.get_person_line(person) == "Léa"
        assert self.instance.get_replacement_page("person") == "persons"
        self.instance._shownPerson = person.uuid
        assert (self.instance.get_replacement_page("person"), self.instance.get_replacement_page("personPreferences")) == ("", "home")
        assert [self.instance.get_information_text(name) for name in ["language", "wakeUpTime", "unknown"]] == ["Langue", "Lever en semaine", "unknown"]
        assert manager.update_person(person.uuid, {"personContacts": {"pager": "12"}}) == True
        assert self.instance.get_contacts_texts(manager.get_person(person.uuid))["pager"] == "pager"

    def test_refused_informations(self):
        home = self.open_home()
        self.create_admin()
        pages = home.get_person_pages()
        person = pages.get_person_manager().create_person("Léa")
        pages.show_person(person.uuid)

        for field, text, refused in [("name", "", "Nom affiché"), ("birthDate", "1/1/2999", "Date de naissance"), ("birthDate", "1/1/1800", "Date de naissance"), ("language", "french", "Langue")]:
            home.get_element(f"person:{field}").receive_text(text)
            self.touch("personSave")
            assert home._accountMessage["displayText"] == HOME_TEXTS["fieldRefused"].format(refused)
            home.get_element(f"person:{field}").receive_text({"name": "Léa"}.get(field, ""))

        # removed by another program during the writing
        assert pages.get_person_manager().remove_person(person.uuid) == True
        pages.save_person()
        pages.save_preferences()
        home.refresh()
        assert home.get_window().windowPage == "persons"

    def test_link_account(self):
        home = self.open_home()
        self.create_admin()
        pages = home.get_person_pages()
        manager = home.get_user_identifier()
        assert manager.create_user("lea", "motdepasse2") == True
        lea, paul = [pages.get_person_manager().create_person(name) for name in ["Léa", "Paul"]]
        pages._shownPerson = lea.uuid
        assert (pages.get_accounts_names(), pages.link_account(lea.uuid, "lea"), pages.link_account(lea.uuid, "lea")) == (["lea", "tetrew"], True, True)
        assert pages.link_account(lea.uuid, "tetrew") == True
        assert (manager.get_user("lea").userPersonUuid, manager.get_user("tetrew").userPersonUuid) == ("", lea.uuid)
        pages._shownPerson = paul.uuid
        assert pages.get_accounts_names() == ["lea"]
        assert pages.link_account(lea.uuid, "") == True
        assert manager.get_person_user(lea.uuid) is None
