"""extra import"""
import unittest

"""core imports"""
from classes.monitors.userMonitor import UserMonitor
from classes.persons.personPreference import PersonPreference
from classes.users.superUser import SuperUser
from classes.users.user import User
from classes.users.userIdentifiers.userIdentifier import UserIdentifier
from classes.users.userRight import UserRight
from classes.users.userRightManager import UserRightManager
from classes.users.userSession import UserSession
from tests.commons.testHelpers.testUserPersons import *

class Test_userPersons_u(UserPersonsTests, unittest.TestCase):
    """
        testing class of the accounts linked to persons: User, UserSession, UserManager, UserRight, UserRightManager, UserClient, UserServer, UserMonitor

            heritage:
                UserPersonsTests

            test list:
                attributes of the account
                attributes of the session
                link between an account and a person
                minimum age of a right
                minimum age refused
                right given to a child
                informations for the programs
                user identifier
                user server
                user monitor
    """
    right = USER_RIGHT_OPEN_DOORS

    def test_user(self):
        user = User(userName="a", userPersonUuid="uuid", readOnly=False)
        assert (user.userPersonUuid, user.userAge, "userPersonUuid: uuid" in str(user), "userAge" in user.to_dict()) == ("uuid", -1, True, False)
        assert (user.set_user_age(7), user.userAge, user.is_old_enough(7), user.is_old_enough(8)) == (True, 7, True, False)
        assert [user.clone().userAge, user.change_category(SuperUser).userAge, user.change_category(SuperUser).userPersonUuid] == [7, 7, "uuid"]

        for age in [-2, "7", True, None]:
            assert user.set_user_age(age) == False
        assert User(isActive=False).is_old_enough(0) == False

        assert user.update({"userPersonUuid": "other"}) == True
        for value in [None, 1, "a\n", "a" * 101]:
            with self.assertRaises(TypeError):
                User(userPersonUuid=value)
            with self.assertRaises(TypeError):
                user.userPersonUuid = value
        with self.assertRaises(PermissionError):
            User().userPersonUuid = "a"
        with self.assertRaises(PermissionError):
            user.userAge = 7

        user._userPersonUuid = 1
        assert (user.check_userPersonUuid_conformity(), user.isConform) == (False, False)
        user._userPersonUuid, user._userAge = "", "7"
        assert (user.check_userAge_conformity(), user.isConform) == (False, False)

        # an account saved before the persons, then a damaged one
        data = User(userName="a").to_dict()
        del data["userPersonUuid"]
        assert User.__init_from_dict__(data).userPersonUuid == ""
        with self.assertRaises(TypeError):
            User.__init_from_dict__({**data, "userPersonUuid": 1})

    def test_session(self):
        session = UserSession(userName="a", userAge=12, readOnly=False)
        assert (session.is_old_enough(12), session.is_old_enough(13), UserSession().is_old_enough(0), UserSession(userAge=12, userSessionIsLocked=True).is_old_enough(1)) == (True, False, False, False)
        assert (session.update({"userAge": 13}), session.userAge, "userAge: 13" in str(session)) == (True, 13, True)

        for value in [None, "12", True, -2]:
            with self.assertRaises(TypeError):
                UserSession(userAge=value)
            with self.assertRaises(TypeError):
                session.userAge = value
        with self.assertRaises(PermissionError):
            UserSession().userAge = 1

        data = session.to_dict()
        with self.assertRaises(TypeError):
            UserSession.__init_from_dict__({**data, "userAge": "12"})
        del data["userAge"]
        assert UserSession.__init_from_dict__(data).userAge == -1
        session._userAge = "12"
        assert (session.check_userAge_conformity(), session.isConform) == (False, False)

    def test_link(self):
        manager = self.manager
        assert (manager.get_user_person("lea").uuid, manager.get_user_person("tetrew"), manager.get_user_person("unknown")) == (self.lea.uuid, None, None)
        assert (manager.get_person_user(self.lea.uuid).userName, manager.get_person_user(""), manager.get_person_user("unknown")) == ("lea", None, None)
        assert manager.get_person_user(self.lea.uuid).userHasPassword == False
        assert manager.get_user("lea").userAge == manager.get_user_age(manager.get_user("lea")) >= 7

        for userName, personUuid in [("unknown", ""), ("tetrew", "unknown"), ("tetrew", self.lea.uuid)]:
            assert manager.set_user_person(userName, personUuid) == False
        assert self.get_events_names() == ["UserNotFound", "FailedChangeUserPerson", "FailedChangeUserPerson"]

        # the same link again, then another category: the person stays
        assert manager.set_user_person("lea", self.lea.uuid) == manager.set_user_category("lea", "Invited") == True
        assert manager.get_user("lea").userPersonUuid == self.lea.uuid
        self.receivedEvents.clear()

        assert manager.set_user_person("lea", "") == True
        assert (self.receivedEvents[0].changedUserPersonName, self.receivedEvents[0].changedUserPersonState) == ("Léa", "unlinked")
        manager._userStorage.save_user = lambda user: False
        assert manager.set_user_person("lea", self.lea.uuid) == False
        assert self.receivedEvents[-1].subEvent == "account not saved"

    def test_remove_person(self):
        assert (self.manager.remove_person(self.lea.uuid), self.manager.remove_person(self.lea.uuid)) == (True, False)
        assert (self.manager.get_user("lea").userPersonUuid, self.manager.get_user("lea").userAge) == ("", -1)

    def test_person_manager(self):
        manager = UserManager(readOnly=False)
        assert manager.get_person_manager() is manager.get_person_manager()
        assert manager.set_person_manager(self.persons) == True
        assert manager.get_person_manager() is self.persons
        assert manager.set_person_manager(None) == UserManager().set_person_manager(self.persons) == False

    def test_minimum_age(self):
        rights = self.manager.get_right_manager()
        session = self.manager.check_session(self.token)
        assert (rights.get_minimum_age(self.right), rights.is_allowed(session, self.right)) == (0, True)
        assert rights.set_right_minimum_age(self.right, 12) == rights.set_right_minimum_age(self.right, 12) == True
        assert [(type(event).__name__, event.subEvent) for event in self.receivedEvents] == [("UserRightMinimumAgeChanged", "12")]
        assert self.manager.is_allowed(self.token, self.right) == self.manager.get_user_rights(self.manager.get_user("lea"))[self.right] == False
        # the other programs receive the answer in the session
        assert self.right in self.manager.check_session(self.token).userRefusedRights
        assert rights.is_allowed(self.manager.get_user("tetrew"), self.right) == True

        # the birth date changes: the right comes back immediately
        assert self.persons.update_person(self.lea.uuid, {"personBirthDate": "2000-01-01"}) == True
        assert self.manager.is_allowed(self.token, self.right) == True
        # age not known: refused
        assert self.persons.update_person(self.lea.uuid, {"personBirthDate": ""}) == True
        assert self.manager.is_allowed(self.token, self.right) == False
        assert rights.set_right_minimum_age(self.right, 0) == self.manager.is_allowed(self.token, self.right) == True

    def test_minimum_age_refused(self):
        rights = self.manager.get_right_manager()

        for name, age, event in [("unknown", 12, "UserRightNotFound"), ("manageUsers", 12, "FailedChangeUserRightMinimumAge"), (self.right, -1, "FailedChangeUserRightMinimumAge"), (self.right, True, "FailedChangeUserRightMinimumAge"), (self.right, "12", "FailedChangeUserRightMinimumAge")]:
            assert rights.set_right_minimum_age(name, age) == False
            assert self.get_events_names() == [event]

        assert rights.get_minimum_age("unknown") == 0
        rights._elementStorage.save_element = lambda element: False
        assert rights.set_right_minimum_age(self.right, 12) == UserRightManager().set_right_minimum_age(self.right, 12) == False

        # without storage, the age is kept until the end of the program
        rights = UserRightManager(readOnly=False)
        assert (rights.set_right_minimum_age(self.right, 12), rights.get_minimum_age(self.right)) == (True, 12)

    def test_minimum_age_of_a_right(self):
        right = UserRight(userRightName="playFilm", userRightCategories=["SuperUser"], userRightMinimumAge=16, readOnly=False)
        assert (UserRight.__init_from_dict__(right.to_dict()).userRightMinimumAge, "userRightMinimumAge: 16" in str(right), right.update({"userRightMinimumAge": 6})) == (16, True, True)

        for value in [-1, 151, True, "6", None]:
            with self.assertRaises(TypeError):
                UserRight(userRightMinimumAge=value)
            with self.assertRaises(TypeError):
                right.userRightMinimumAge = value
        with self.assertRaises(PermissionError):
            UserRight().userRightMinimumAge = 6

        # a younger age than the one of the right, chosen by the administrator: the other programs must know it
        right.userRightMinimumAge = 16
        assert self.manager.get_right_manager().add_right(right) == True
        assert self.manager.is_allowed(self.token, "playFilm") == False
        assert self.manager.get_right_manager().set_right_minimum_age("playFilm", 6) == True
        assert "playFilm" in self.manager.check_session(self.token).userAllowedRights

        right._userRightMinimumAge = "6"
        assert (right.check_userRightMinimumAge_conformity(), right.isConform) == (False, False)

    def test_right_given_to_a_child(self):
        assert self.manager.get_right_manager().set_right_minimum_age(self.right, 12) == True
        assert self.manager.set_user_right("lea", self.right, "allowed") == True
        assert (self.manager.get_user("lea").userAllowedRights, self.manager.is_allowed(self.token, self.right)) == ([self.right], True)
        # the age is not needed anymore: nothing has to be written
        assert self.manager.get_right_manager().set_right_minimum_age(self.right, 0) == True
        assert self.manager.set_user_right("lea", self.right, "allowed") == True
        assert self.manager.get_user("lea").userAllowedRights == []
        # the category does not give this right
        assert self.manager.set_user_right("lea", "manageDevices", "refused") == True
        assert self.manager.get_user("lea").userRefusedRights == []

    def test_programs(self):
        manager = self.manager
        assert manager.ask_person_access(["age"], "films") == True
        assert manager.get_person_information(self.token, "age", "films") is None
        assert self.persons.get_access_manager().set_access("application", "films", "age", True) == True
        assert manager.get_person_information(self.token, "age", "films") >= 7
        assert (manager.is_old_enough(self.token, 6), manager.is_old_enough(self.token, 99), manager.is_old_enough("unknown", 0)) == (True, False, False)

        assert manager.add_person_preference(PersonPreference(personPreferenceName="films.room"), "films") == True
        assert manager.add_person_preference(None, "films") == False
        assert manager.set_person_preference(self.token, "films.room", "Salon", "films") == True
        assert manager.set_person_preference(self.token, "films.room", "Salon", "other") == False
        assert manager.set_own_preference(self.token, "wakeUpTime", "07:30") == True
        assert self.persons.get_person(self.lea.uuid).personPreferences == {"films.room": "Salon", "wakeUpTime": "07:30"}

        # nothing with a locked session, or without person
        assert manager.lock_session(self.token) == True
        adminToken = manager.login("tetrew", PASSWORD).userSessionToken
        for token in [self.token, adminToken, "unknown", None]:
            assert manager.get_person_information(token, "age", "films") is None
            assert manager.set_person_preference(token, "films.room", "Cuisine", "films") == manager.set_own_preference(token, "wakeUpTime", "08:00") == False

    def test_user_identifier(self):
        identifier = UserIdentifier(readOnly=False)
        assert identifier.get_person_information("a", "age", "films") is None
        assert identifier.set_person_preference("a", "b", 1, "films") == identifier.ask_person_access(["age"], "films") == identifier.add_person_preference(PersonPreference(), "films") == identifier.is_old_enough("a", 1) == False

    def test_user_server(self):
        server = UserServer(readOnly=False)
        server._userIdentifier = self.manager
        assert [server.get_reader_name("media", name) for name in ["films", "", "media", None]] == ["media:films", "media", "media", "media"]
        assert server.get_answer("media", "askPersonAuthorization", {"informationsNames": ["age"]}) == True
        assert self.persons.get_access_manager().get_access("system", "media") is not None
        assert server.get_answer("media", "unknown", {}) is None

    def test_user_monitor(self):
        monitor = UserMonitor(readOnly=False)
        assert monitor.set_user_manager(self.manager) == True
        monitor.on_event = self.receivedEvents.append
        assert monitor.check() == True
        self.receivedEvents.clear()

        for personUuid, state in [("", "unlinked"), (self.lea.uuid, "linked")]:
            assert self.manager.set_user_person("lea", personUuid) == monitor.check() == True
            assert (self.get_last_event().changedUserPersonState, self.receivedEvents[-1].targetUserName) == (state, "lea")

    def get_last_event(self):
        """
            method used for get the last received event about a person
        """
        return [event for event in self.receivedEvents if hasattr(event, "changedUserPersonState")][-1]
