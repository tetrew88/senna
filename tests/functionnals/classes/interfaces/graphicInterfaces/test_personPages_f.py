"""extra import"""
import unittest

"""core imports"""
from tests.commons.testHelpers.testHome import *
from globalValues import *
from classes.persons.personPreference import PersonPreference

class Test_personPages_f(HomeUsersTests, unittest.TestCase):
    """
        functional testing class of the PersonPages, in the GraphicInterfaceApplication

            heritage:
                HomeUsersTests

            test scenarios:
                1. The administrator creates a person, writes its birth date, links its account: the account has an age
                2. Minimum age of a right: refused for a child, then given to this child
                3. Family: the relation is written for the two persons
                4. Preferences of the core and of a program, text refused then corrected
                5. Access asked by a program, allowed then forgotten
                6. A person without right only changes its own preferences
    """
    def open_as_admin(self):
        """
            method used for open the interface with an administrator, and the account of a child
        """
        home = self.open_home()
        self.create_admin()
        self.manager = home.get_user_identifier()
        self.persons = self.manager.get_person_manager()
        assert self.manager.create_user("lea", "motdepasse2", "SuperUser") == True

        return home

    def create_child(self, home):
        """
            method used for create a child on the pages of the interface, with its account
        """
        home.show_account_page("account")
        self.touch("showPersons")
        self.write_in(newPersonName="Léa")
        self.touch("createPerson")
        self.wait_message("persons", "personChanged")
        self.child = self.persons.get_persons()[0]
        self.touch(f"person:{self.child.uuid}")
        self.write_in(**{"person:birthDate": "8/3/2019", "contact:phone": "0102030405"})
        self.touch("personSave")
        self.wait_message("person", "personChanged")
        home.get_element("personUser").choose_value("lea")
        assert self.wait_for(lambda: self.manager.get_person_user(self.child.uuid) is not None) == True
        self.wait_message("person", "personChanged")

    def test_scenario_person_account_and_age(self):
        home = self.open_as_admin()
        self.create_child(home)

        child = self.persons.get_person(self.child.uuid)
        assert (child.personBirthDate, child.personContacts) == ("2019-03-08", {"phone": "0102030405"})
        assert self.manager.get_user("lea").userAge == child.personAge > 0
        assert home.get_element("personAge").displayText == f"{child.personAge} ans"

        # a date which does not exist: nothing is saved, the text stays in the field
        self.write_in(**{"person:birthDate": "31/02/2019", "person:firstName": "Léa"})
        self.touch("personSave")
        self.wait_message("person", "personFailed")
        assert home.get_element("personMessage").displayText == "À corriger : Date de naissance"
        assert self.wait_for(lambda: home.get_element("person:birthDate").inputValue == "31/02/2019") == True
        assert self.persons.get_person(child.uuid).personFirstName == ""

        # the account shows its person
        home.show_user("lea")
        self.touch("showUserPerson")
        assert home.get_window().windowPage == "person"

        # removed after the second touch: the account stays
        self.touch("removePerson")
        home.refresh()
        self.touch("removePerson")
        self.wait_page("persons")
        assert (self.persons.get_persons(), self.manager.get_user("lea").userPersonUuid) == ([], "")

    def test_scenario_minimum_age(self):
        home = self.open_as_admin()
        self.create_child(home)
        right = USER_RIGHT_OPEN_DOORS
        assert self.manager.get_user_rights(self.manager.get_user("lea"))[right] == True

        home.get_person_pages().show_page("rightsAges")
        home.get_element(f"age:{right}").choose_value(18)
        self.wait_message("rightsAges", "personChanged")
        assert self.manager.get_user_rights(self.manager.get_user("lea"))[right] == False
        # an administrator always has all the rights, even without birth date
        assert home.is_allowed(right) == True

        home.show_user("lea")
        self.touch("showUserRights")
        assert home.get_element(f"right:{right}").switchIsOn == False
        home.change_right(right, True)
        self.wait_message("userRights", "userChanged")
        assert self.manager.get_user_rights(self.manager.get_user("lea"))[right] == True

    def test_scenario_family(self):
        home = self.open_as_admin()
        self.create_child(home)
        parent = self.persons.create_person("Paul")
        home.get_person_pages().show_person(self.child.uuid)
        self.touch("showRelations")
        home.get_element(f"relation:{parent.uuid}").choose_value("parent")
        self.wait_message("personRelations", "personChanged")
        assert self.persons.get_person(parent.uuid).personRelations == {self.child.uuid: "child"}

    def test_scenario_preferences(self):
        home = self.open_as_admin()
        self.create_child(home)
        assert self.manager.add_person_preference(PersonPreference(personPreferenceName="meteo.city", personPreferenceText="Ville", personPreferenceGroup="Météo"), "meteo") == True
        self.touch("showPreferences")

        self.write_in(**{"preference:dayTemperature": "20,5", "preference:wakeUpTime": "29:00", "preference:meteo.city": "Lyon"})
        self.touch("personPreferencesSave")
        self.wait_message("personPreferences", "personFailed")
        assert self.persons.get_person(self.child.uuid).personPreferences == {}
        assert self.wait_for(lambda: home.get_element("preference:dayTemperature").inputValue == "20,5") == True

        self.write_in(**{"preference:wakeUpTime": "7h30"})
        home.get_element("preference:filmSubtitles").choose_value(False)
        home.get_element("preference:lightTone").choose_value("warm")
        home.get_element("preference:foodDiets").choose_value("vegan")
        self.touch("personPreferencesSave")
        self.wait_message("personPreferences", "personChanged")
        assert self.persons.get_person(self.child.uuid).personPreferences == {"dayTemperature": 20.5, "wakeUpTime": "07:30", "meteo.city": "Lyon", "filmSubtitles": False, "lightTone": "warm", "foodDiets": ["vegan"]}

        # an empty field erases the preference
        self.write_in(**{"preference:dayTemperature": ""})
        self.touch("personPreferencesSave")
        assert self.wait_for(lambda: "dayTemperature" not in self.persons.get_person(self.child.uuid).personPreferences) == True

    def test_scenario_accesses(self):
        home = self.open_as_admin()
        home.get_person_pages().show_page("personAuthorizations")
        assert home.get_element("noAccess") is not None
        assert self.manager.ask_person_access(["age"], "films") == True
        home.refresh()
        accesses = self.persons.get_access_manager()

        self.touch("access:application:films:age")
        self.wait_message("personAuthorizations", "personChanged")
        assert accesses.is_allowed("application", "films", "age") == True
        self.touch("forget:application:films")
        assert self.wait_for(lambda: accesses.get_accesses() == []) == True

    def test_scenario_own_preferences(self):
        home = self.open_as_admin()
        self.create_child(home)
        parent = self.persons.create_person("Paul")
        home.logout_user()
        home.show_page("login")
        self.login("lea", "motdepasse2")
        self.wait_page("home")
        home.show_account_page("account")
        assert home.get_element("showPersons") is None

        self.touch("ownPreferences")
        self.write_in(**{"preference:musicArtists": "Daft Punk, Air"})
        self.touch("personPreferencesSave")
        self.wait_message("personPreferences", "personChanged")
        assert self.persons.get_person(self.child.uuid).personPreferences == {"musicArtists": ["Daft Punk", "Air"]}

        # the pages of the administrator, and the preferences of somebody else, never open
        for page in ["persons", "person", "personRelations", "personAuthorizations", "rightsAges"]:
            home.get_person_pages().show_page(page)
            assert home.get_window().windowPage == "home", page
        home.get_person_pages().show_person(parent.uuid, "personPreferences")
        assert home.get_window().windowPage == "home"


if __name__ == "__main__":
    unittest.main()
