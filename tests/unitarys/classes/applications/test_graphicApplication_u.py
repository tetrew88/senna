"""extra import"""
import unittest
from unittest import mock

"""core imports"""
from classes.persons.personPreference import PersonPreference
from classes.applications.graphicApplication import *
from classes.users.userIdentifiers.userManager import UserManager
from classes.users.userStorages.userStorage import UserStorage
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testGraphicApplications import *

class Test_graphicApplication_u(GraphicApplicationTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the GraphicApplication

            heritage:
                GraphicApplicationTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                class conformity
                bad creation
                create_window and create_content
                get_element
                create_theme
                repeat
                on_start
                stop asked before the opening
                no screen
                get_user_theme_path
                user session
                run_for_visitor
                rights of the user
                pin of the locked screen
    """

    coreClass = GraphicApplication

    def setUp(self):
        self.userThemeMethod = GraphicApplication.get_user_theme_path
        GraphicApplicationTests.setUp(self)
        self.instance = self.create_graphic_application()

    def test_class_conformity(self):
        assert isinstance(self.instance, Application)
        assert (self.instance.classType, self.instance.className) == ("GraphicApplication", "GraphicApplication")
        assert self.instance.isConform == True
        assert GraphicApplication().readOnly == True

    def test_bad_creation(self):
        with self.assertRaises(TypeError):
            GraphicApplication(applicationDirectory=1)

    def test_create_window(self):
        window = self.instance.create_window()
        assert isinstance(window, GraphicWindow)
        assert window.windowTitle == "weather"
        assert self.instance.create_content(window) is None

    def test_get_element(self):
        assert self.instance.get_window() is None
        assert self.instance.get_element("label") is None
        self.instance._window = self.instance.create_window()
        label = self.instance.get_element_class("Label")(elementName="label")
        self.instance._window.add_element(label)
        assert self.instance.get_element("label") is label

    def test_create_theme(self):
        assert self.instance.create_theme().get_color("accent") == GRAPHIC_THEME_COLORS["accent"]
        self.write_file(self.themePath, '{"themeColors": {"accent": "#00ff00"}}')
        assert self.instance.create_theme().get_color("accent") == "#00ff00"
        self.write_file(self.themePath, '{"themeColors": {"accent": 1}}')
        assert self.instance.create_theme().get_color("accent") == GRAPHIC_THEME_COLORS["accent"]
        assert "the theme of the user is not conform" in self.read_log(self.instance)

    def test_repeat(self):
        calls = []
        assert self.instance.repeat(lambda: calls.append(1), 0.01) == True
        assert self.instance.repeat("print", 1) == False
        assert self.wait_for(lambda: len(calls) >= 2) == True
        self.instance.end_window()
        assert self.instance._timers == []

    def test_on_start(self):
        # the user closes the window after a short time
        self.instance.repeat(lambda: self.instance.get_window().close(), 0.05)
        self.instance.on_start()
        assert self.instance.is_stop_asked() == True
        assert self.instance.get_window().get_widget() is None

    def test_stop_before_the_opening(self):
        self.instance.ask_stop()
        self.instance.on_start()
        assert self.instance.get_window().get_widget() is None

    def test_no_screen(self):
        with mock.patch.object(QtTool, "create_application", return_value=False):
            with self.assertRaises(RuntimeError):
                self.instance.on_start()

    def test_widget(self):
        # the widget is created with the window, not before
        assert self.instance.prepare_start() is None
        assert self.instance._widgetServer is None

        element = mock.Mock()
        self.instance.receive_widget_change(element, 5)
        assert element.receive_change.called == False
        assert self.wait_for(lambda: element.receive_change.called) == True

    def test_shared_window(self):
        application = self.create_graphic_application(name="shared")
        # nothing to share yet, or an application which does not want it
        assert application.update_window_state() is None
        assert application.execute_window_action(WINDOW_ACTION_SHOW) is None
        application.windowIsShared = False
        assert application.share_window() == False
        application.windowIsShared = True
        application._window = application.create_window()
        application._window.open()
        self.addCleanup(application.end_window)
        self.addCleanup(application.stop_widget)
        assert application.share_window() == True
        state = application._widgetServer._windowState
        assert (state["isVisible"], state["picture"]) == (True, "")
        application.execute_window_action(WINDOW_ACTION_PICTURE)
        assert application._widgetServer._windowState["picture"] != ""
        application.execute_window_action("unknown")
        application.execute_window_action(WINDOW_ACTION_CLOSE)
        # a hidden window does not keep its picture
        assert (application._widgetServer._windowState["isVisible"], application._widgetServer._windowState["picture"]) == (False, "")
        application.execute_window_action(WINDOW_ACTION_SHOW)
        assert application._widgetServer._windowState["isVisible"] == True

    def test_get_user_theme_path(self):
        path = self.userThemeMethod(self.instance)
        assert os.path.basename(path) == GRAPHIC_THEME_FILE_NAME
        assert os.path.basename(os.path.dirname(path)) == SENNA_USER_FOLDER_NAME

    def test_user_session(self):
        application = self.instance
        assert (application.create_user_identifier(), application.get_user_identifier(), application.get_user_session()) == (None, None, False)

        manager = UserManager(readOnly=False)
        assert manager.open(UserStorage()) == True
        assert manager.create_first_administrator("tetrew", "motdepasse") == True
        token = manager.login("tetrew", "motdepasse").userSessionToken

        # the visitor is connected, but this application does not ask a login
        assert application.set_user_session_token(token) == True
        assert application.get_user_session() == False

        with mock.patch.object(application, "create_user_identifier", return_value=manager) as create:
            assert application.get_user_session().has_category("SuperUser") == True
            assert application.get_user_identifier() is manager
        create.assert_called_once_with()
        assert application.set_user_session_token(1) == GraphicApplication().set_user_session_token(token) == False
        assert token not in str(application) + application.to_json()

    def test_run_for_visitor(self):
        # the visitor leaves immediately
        webWindow = mock.Mock()
        webWindow.open.side_effect = lambda window: self.instance.ask_stop()
        assert self.instance.run_for_visitor(webWindow) == APPLICATION_SUCCESS_CODE
        assert webWindow.open.call_count == 1
        assert os.path.exists(self.instance.get_data_path(APPLICATION_RUNNING_FILE_NAME)) == False

        # the widget is created for the methods of the user, but not given to the home page
        assert self.instance.start_widget() == False
        with mock.patch.object(self.instance, "create_widget", return_value=mock.Mock()):
            assert self.instance.start_widget() == True
        assert self.instance._widgetServer is None

    def test_run_for_visitor_with_errors(self):
        with mock.patch.object(self.instance, "on_start", side_effect=RuntimeError("first")), mock.patch.object(self.instance, "on_stop", side_effect=RuntimeError("second")):
            assert self.instance.run_for_visitor(mock.Mock()) == APPLICATION_FAILURE_CODE

        assert all(text in self.read_log(self.instance) for text in ("first", "second"))

    def test_rights_of_the_user(self):
        application = self.instance
        # no login asked on the screen: everything is allowed
        assert (application.get_right_user(), application.is_allowed("openDoors"), application.check_right("manageUsers")) == (None, True, True)

        # visitor who entered with the password of the house: an inhabitant, never an administrator
        application._webWindow = mock.Mock()
        assert [application.is_allowed(name) for name in ["openDoors", "manageUsers", "changeSettings"]] == [True, False, False]

        manager = UserManager(readOnly=False)
        assert manager.open(UserStorage()) == True
        assert manager.create_first_administrator("tetrew", "motdepasse") == manager.create_user("lea", "motdepasse") == True
        assert application.set_user_session_token(manager.login("lea", "motdepasse").userSessionToken) == True
        # the visitor has an account, but this application does not read the accounts
        assert (application.get_right_user(), application.is_allowed("controlLights")) == (False, False)

        application._rightManager = None
        with mock.patch.object(application, "create_user_identifier", return_value=manager):
            assert [application.is_allowed(name) for name in ["controlLights", "openDoors"]] == [True, False]
            assert application.get_right_manager() is manager.get_right_manager()
            assert application.check_right("openDoors") == False
            assert manager.set_user_right("lea", "openDoors", "allowed") == True
            assert application.check_right("openDoors") == True

    def test_keyboard(self):
        application = self.instance
        assert application.get_keyboard_mode() == "never"
        assert application.set_keyboard_mode("other") == application.set_keyboard_mode("auto", "other") == application.show_keyboard(None) == application.hide_keyboard() == False
        window = application._window = GraphicWindow(elementName="window", readOnly=False)
        window.add_element(GraphicElement.get_element_class("TextInput")(elementName="field", readOnly=False))
        assert window.open() == True
        self.addCleanup(application.end_window)
        field = QtTool.get_text_fields(window.get_widget())[0]
        assert (application.set_keyboard_mode("auto"), application.get_keyboard_mode()) == (True, "auto")

        with mock.patch("classes.tools.systemTools.systemTool.SystemTool.is_keyboard_available", return_value=True):
            # a computer: only the finger shows the keyboard, and a real key hides it
            application.receive_text_field(field, False)
            assert window.get_keyboard() is None
            application.receive_text_field(field, True)
            keyboard = window.get_keyboard()
            assert (keyboard.get_field() is field, keyboard.keyboardLayout) == (True, KeyboardTool.get_language_layout())
            application.receive_text_field(field, True)
            assert window.get_keyboard() is keyboard
            application.receive_real_key()
            assert window.get_keyboard() is None

        with mock.patch("classes.tools.systemTools.systemTool.SystemTool.is_keyboard_available", return_value=False):
            # no keyboard plugged, but the user writes with the one of another computer (example: VNC)
            application.receive_text_field(field, False)
            assert window.get_keyboard() is None
            application.receive_text_field(field, True)
            application.receive_text_field(None, False)
            assert window.get_keyboard() is None
            application.receive_text_field(field, False)
            assert window.get_keyboard() is not None

        # another keyboard, always shown
        assert application.set_keyboard_mode("always", "qwertz") == True
        assert window.get_keyboard() is None
        application.receive_text_field(field, False)
        application.receive_real_key()
        keyboard = window.get_keyboard()
        assert keyboard.keyboardLayout == "qwertz"
        keyboard.press_key("hide")
        assert self.wait_for(lambda: window.get_keyboard() is None) == True

    def test_lock(self):
        application = self.instance
        # nobody has to login here: there is no password to ask
        assert (application.lock_screen(), application.is_screen_locked(), application.show_lock_screen()) == (False, False, False)

        manager = UserManager(readOnly=False)
        assert manager.open(UserStorage()) == True
        assert manager.create_first_administrator("tetrew", "motdepasse") == True
        token = manager.login("tetrew", "motdepasse").userSessionToken
        assert application.set_user_session_token(token) == True

        with mock.patch.object(application, "create_user_identifier", return_value=manager):
            assert (application.lock_screen("childTime"), application.get_right_user(), application.is_allowed("controlLights")) == (True, False, False)
            assert application._lockReason == "childTime"
            assert self.wait_for(lambda: manager.check_session(token).userSessionIsLocked) == True
            assert application.unlock_screen("motdepasse-faux") == False
            assert application.unlock_screen("motdepasse") == True
            assert self.wait_for(lambda: application.is_screen_locked() == False) == True
            assert application.is_allowed("controlLights") == True

            # expired: a visitor logs in on the page of the server, a user of the screen here
            assert manager.logout(token) == True
            assert application.mark_locked("expired") == False
            application._lockReason, application._lockUserName = ("expired", "tetrew")
            assert application.unlock_screen("motdepasse") == False
            application._userIsVisitor = False
            assert application.unlock_screen("motdepasse") == True
            assert application._userSessionToken != token
            application.forget_locked_user()
            assert application._userSessionToken == ""

    def test_lock_pin(self):
        application = self.instance
        manager = UserManager(readOnly=False)
        assert manager.open(UserStorage()) == True
        assert manager.create_first_administrator("tetrew", "motdepasse") == True
        token = manager.login("tetrew", "motdepasse").userSessionToken
        assert application.set_user_session_token(token) == True
        window = application.create_window()
        application._window = window
        assert window.open() == True
        self.addCleanup(window.remove_widget)

        with mock.patch.object(application, "create_user_identifier", return_value=manager):
            assert manager.change_pin(token, "motdepasse", "1234") == True
            assert application.lock_screen() == True
            assert self.wait_for(lambda: application._lockScreen.get_element("lockPin") is not None) == True
            application.ask_pin_unlock("4321")
            assert self.wait_for(lambda: application._unlockInProgress == False) == True
            assert application._lockScreen.lockMessage == application.get_lock_text("pinRefused")
            application.ask_pin_unlock("1234")
            assert self.wait_for(lambda: application.is_screen_locked() == False) == True

            # too many errors, then a closed session: only the password stays
            for reason in ["pinBlocked", "pinUnavailable"]:
                assert application.lock_screen() == True
                assert self.wait_for(lambda: application._lockScreen.lockHasPin) == True

                if reason == "pinUnavailable":
                    manager.logout(application._userSessionToken)
                else:
                    manager._pinErrors["tetrew"] = MAX_PIN_ERRORS - 1

                assert application.unlock_screen_with_pin("4321") == False
                assert application._lockScreen.lockMessage == application.get_lock_text(reason)
                assert self.wait_for(lambda: application._lockScreen.lockHasPin == False) == True
                assert application.unlock_screen("motdepasse") == (reason == "pinBlocked")
                self.wait_for(lambda: application.is_screen_locked() == False, 1) if reason == "pinBlocked" else None

            with mock.patch.object(manager, "is_available", return_value=False):
                assert application.unlock_screen_with_pin("4321") == False
                assert application._lockScreen.lockMessage == application.get_lock_text("unavailable")

    def test_persons(self):
        application = GraphicApplication(applicationName="films", readOnly=False)
        # nobody has to login: everything is allowed, but there is no person
        assert (application.is_old_enough(99), application.get_person_information("age")) == (True, None)
        assert application.set_person_preference("a", 1) == application.ask_person_access(["age"]) == application.add_person_preference(PersonPreference()) == False

        identifier = mock.Mock()
        identifier.check_session.return_value = UserSession(userName="lea", userAge=7)
        identifier.get_person_information.return_value = 7
        application._userIdentifier = identifier
        application._userSessionToken = "token"
        assert (application.is_old_enough(7), application.is_old_enough(8), application.get_person_information("age")) == (True, False, 7)
        identifier.get_person_information.assert_called_once_with("token", "age", "films")
        application.set_person_preference("films.room", "Salon")
        identifier.set_person_preference.assert_called_once_with("token", "films.room", "Salon", "films")
        application.ask_person_access(["age"])
        identifier.ask_person_access.assert_called_once_with(["age"], "films")
        preference = PersonPreference()
        application.add_person_preference(preference)
        identifier.add_person_preference.assert_called_once_with(preference, "films")

        identifier.check_session.return_value = False
        assert application.is_old_enough(0) == False
