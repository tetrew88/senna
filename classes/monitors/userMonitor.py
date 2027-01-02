"""core imports"""
from globalValues import USER_PERSON_LINKED
from globalValues import USER_PERSON_UNLINKED
from globalValues import USER_RIGHT_ALLOWED
from globalValues import USER_RIGHT_DEFAULT
from globalValues import USER_RIGHT_REFUSED
from classes.monitors.monitor import *
from classes.tools.passwordTools.passwordTool import PasswordTool
from classes.tools.userTools.userTool import UserTool
from classes.users.user import User
from classes.users.userIdentifiers.userManager import UserManager
from classes.events.userEvents.userEvent import UserEvent
from classes.events.userEvents.userOperationEvents.userCategoryChanged import UserCategoryChanged
from classes.events.userEvents.userOperationEvents.userLoggedIn import UserLoggedIn
from classes.events.userEvents.userOperationEvents.userLoggedOut import UserLoggedOut
from classes.events.userEvents.userOperationEvents.userPasswordChanged import UserPasswordChanged
from classes.events.userEvents.userOperationEvents.userPinChanged import UserPinChanged
from classes.events.userEvents.userOperationEvents.userPinRemoved import UserPinRemoved
from classes.events.userEvents.userOperationEvents.userPersonChanged import UserPersonChanged
from classes.events.userEvents.userOperationEvents.userRightsChanged import UserRightsChanged
from classes.events.userEvents.userOperationEvents.userSessionExpired import UserSessionExpired
from classes.events.userEvents.userOperationEvents.userSessionLocked import UserSessionLocked
from classes.events.userEvents.userOperationEvents.userSessionUnlocked import UserSessionUnlocked
from classes.events.userEvents.userStateEvents.userActivated import UserActivated
from classes.events.userEvents.userStateEvents.userDisabled import UserDisabled
from classes.events.userEvents.userStorageEvents.userRegistered import UserRegistered
from classes.events.userEvents.userStorageEvents.userUnregistered import UserUnregistered
from classes.events.errors.userErrors.userOperationErrors.userLoginPaused import UserLoginPaused

"""basic values"""
BASIC_DESCRIPTION = "instance of user monitor"
BASIC_CLASS_DESCRIPTION = "class which watches the accounts of a UserManager and signals the logins, the logouts, the repeated wrong passwords and the changes of the accounts"

class UserMonitor(Monitor):
    """
        class which watches the accounts of a UserManager and signals the logins, the logouts, the repeated wrong passwords and the changes of the accounts
        (it only signals: it never closes a session, and never changes or disables an account, the administrator decides)
            heritage:
                MainClass
                Monitor

            example:
                class MyMonitor(UserMonitor):
                    def on_event(self, event):
                        if isinstance(event, UserLoginPaused):
                            print("somebody tries passwords:", event.targetUserName)

                manager = UserManager.create_computer_manager(usersDirectory)

                monitor = MyMonitor(monitorName="users", logFilePath="logs/users.log", readOnly=False)
                monitor.set_user_manager(manager)
                monitor.start()

                print(monitor.get_connected_users())   # ["lea", "tetrew"]

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                monitorName: str
                monitorInterval: int or float (in seconds)
                logFilePath: str

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                monitor informations:
                    monitorName: name of the monitor, written in its log (str)
                    monitorInterval: duration between two checks, in seconds (float)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)

                monitor work informations (never saved: a monitor loaded from a dict is not started and has no manager):
                    monitorIsRunning: allow to know if the monitor works in the background (bool) (readonly)
                    monitorCheckCount: number of checks done (int) (readonly)
                    monitorLastCheckDatetime: datetime of the last check, in UTC (datetime (None: no check done)) (readonly)
                    monitorUserCount: number of accounts, seen at the last check (int) (readonly)
                    monitorConnectedUserCount: number of users who have an open session, seen at the last check (int) (readonly)
                    userManager: manager of the watched accounts, see set_user_manager (UserManager (None: nothing is watched)) (readonly)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            events of a user:
                UserLoggedIn, UserLoggedOut: a session is open, or closed (logout, new password, disabled account...)
                UserSessionExpired: a session has reached its end
                UserSessionLocked, UserSessionUnlocked: a session waits the password of its user, or received it
                UserLoginPaused: too many wrong passwords, a pause starts (without name if the name is not the one of an account)
                UserRegistered, UserUnregistered: new account, removed account
                UserCategoryChanged, UserRightsChanged, UserPasswordChanged, UserPinChanged, UserPinRemoved, UserActivated, UserDisabled: changed account

            limits:
                - the first check only learns the accounts and the sessions: what existed before is not signaled
                - the accounts and the sessions are the ones of the storage: they are signaled even if another program changed them
                - the wrong passwords are only known by the manager which received them: give this one to the monitor
                - a session opened and closed between two checks is not seen: on_event of the UserManager receives it
                - the on_event of the UserManager must not call the monitor: each one could wait for the other without end
                - a connected user has an open session: with "stay connected", it stays connected when its window is closed

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: UserMonitor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: UserMonitor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: UserMonitor)

                set methods:
                    set_user_manager: method used for give the manager of the accounts to watch, the monitor only reads them (return: bool (False if the monitor is locked, or if the value is not a manager))
                    forget_checks: method used for forget the previous checks: the next one learns the accounts again, without signal them (return: None)

                get methods:
                    get_connected_users: method used for get the users who had an open session at the last check (return: list of str (their names, in the order of the alphabet))

                user check methods:
                    execute_check: work of the monitor, called at each check (return: bool (True if all is good, False if a login is paused, if the accounts can not be read or if the monitor has no manager))
                    check_users: method used for read the accounts and the sessions, then signal what changed since the last check (return: bool (False if the accounts can not be read: nothing is signaled as removed))
                    get_open_sessions: method used by check_users for keep the sessions which can still be used: not expired, and whose account is active (return: dict ({fingerprint of the session: UserSession}))
                    signal_users_changes: method used by check_users for signal the new accounts, the removed ones and the changed ones (return: None)
                    signal_user_changes: method used by signal_users_changes for signal what changed in one account (return: None)
                    get_right_state: method used by signal_user_changes for know if an administrator changed a right for a person (return: str (USER_RIGHT_ALLOWED, USER_RIGHT_REFUSED or USER_RIGHT_DEFAULT))
                    signal_sessions_changes: method used by check_users for signal the opened sessions, the closed ones and the expired ones (return: None)
                    check_logins: method used for signal the repeated wrong passwords: the manager started a pause, or made it longer after a new error (return: bool (False if a pause is in progress))

                event methods:
                    get_event_classes: method used for get the classes of the events of the monitor (return: dict ({name of the operation: class of the event}))
                    get_event_text: method used for get the text of an event written in the log, with the name of the user (return: str)
                    emit_user_event: method used for create an event about a user and emit it (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, monitorName: str = "", monitorInterval: float = MONITOR_INTERVAL, logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "UserMonitor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "UserMonitor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            Monitor.__init__(self,
                             monitorName=monitorName,
                             monitorInterval=monitorInterval,
                             logFilePath=logFilePath,
                             id=id,
                             readOnly=readOnly,
                             classType=classType,
                             description=description,
                             extraData=extraData,
                             classId=classId,
                             classLevel=classLevel,
                             classCode=classCode,
                             className=className,
                             isActive=isActive,
                             instanceVersion=instanceVersion,
                             classDescription=classDescription,
                             tags=tags,
                             sourceName=sourceName,
                             timeToLive=timeToLive,
                             priority=priority
                             )

            # manager of the watched accounts: never saved
            self._userManager = None

            self.forget_checks()

        except Exception as error:
            raise error

    ###Properties###
    @property
    def userManager(self):
        return self._userManager

    @userManager.setter
    def userManager(self, value):
        raise PermissionError("readOnly attribute, see set_user_manager")

    @property
    def monitorUserCount(self):
        count = 0

        if self._watchedUsers is not None:
            count = len(self._watchedUsers)

        return count

    @monitorUserCount.setter
    def monitorUserCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def monitorConnectedUserCount(self):
        return len(self.get_connected_users())

    @monitorConnectedUserCount.setter
    def monitorConnectedUserCount(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """set methods"""
    def set_user_manager(self, userManager: UserManager):
        """
            method used for give the manager of the accounts to watch, the monitor only reads them

                return:
                    bool (False if the monitor is locked, or if the value is not a manager)
        """
        success = False

        if self.readOnly == False and self.check_attribute_type_conformity(userManager, UserManager):
            with self._monitorLock:
                self._userManager = userManager
                # the accounts of the previous manager are forgotten
                self.forget_checks()
                success = True

        return success

    def forget_checks(self):
        """
            method used for forget the previous checks: the next one learns the accounts again, without signal them

                return:
                    None
        """
        # accounts and sessions of the last check, None: never read. {name key: User}, {fingerprint of the session: UserSession}
        self._watchedUsers = None
        self._watchedSessions = {}

        # pauses already signaled: {counter of the manager: number of errors}
        self._signaledPauses = {}

        # allow to signal only one time that the accounts can not be read
        self._usersAreAvailable = True

    """get methods"""
    def get_connected_users(self):
        """
            method used for get the users who had an open session at the last check

                return:
                    list of str (their names, in the order of the alphabet)
        """
        # one name for each user, even with several sessions
        names = {UserTool.get_user_name_key(session.userName): session.userName for session in self._watchedSessions.values()}

        return [names[key] for key in sorted(names)]

    """user check methods"""
    def execute_check(self):
        """
            work of the monitor, called at each check

                return:
                    bool (True if all is good, False if a login is paused, if the accounts can not be read or if the monitor has no manager)
        """
        success = False

        if self.userManager is not None:
            # both are done: a problem on the accounts does not hide the wrong passwords
            usersAreGood = self.check_users()
            loginsAreGood = self.check_logins()
            success = usersAreGood and loginsAreGood

        return success

    def check_users(self):
        """
            method used for read the accounts and the sessions, then signal what changed since the last check

                return:
                    bool (False if the accounts can not be read: nothing is signaled as removed)
        """
        success = False

        with self._monitorLock:
            # the sessions before the accounts: a user created between the two readings is never unknown
            sessions = self.userManager.read_sessions()
            users = self.userManager.read_users()

            if sessions is not None and users is not None:
                success = True
                oldUsers = self._watchedUsers
                oldSessions = self._watchedSessions
                newUsers = {UserTool.get_user_name_key(user.userName): user for user in users}
                newSessions = self.get_open_sessions(sessions, newUsers)

                # before the events: on_event can use get_connected_users
                self._watchedUsers = newUsers
                self._watchedSessions = newSessions

                # None: first check, it only learns
                if oldUsers is not None:
                    self.signal_users_changes(oldUsers, newUsers)
                    self.signal_sessions_changes(oldSessions, newSessions, {**oldUsers, **newUsers})

            elif self._usersAreAvailable:
                self.emit_monitor_event("failedCheck", "accounts not available")

            self._usersAreAvailable = success

        return success

    def get_open_sessions(self, sessions: list, users: dict):
        """
            method used by check_users for keep the sessions which can still be used: not expired, and whose account is active
            (sessions: list(UserSession), users: {name key: User})

                return:
                    dict ({fingerprint of the session: UserSession})
        """
        openSessions = {}

        for session in sessions:
            user = users.get(UserTool.get_user_name_key(session.userName))

            if user is not None and user.isActive and session.isExpired == False:
                openSessions[session.userSessionFingerprint] = session

        return openSessions

    def signal_users_changes(self, oldUsers: dict, newUsers: dict):
        """
            method used by check_users for signal the new accounts, the removed ones and the changed ones

                return:
                    None
        """
        for key, user in newUsers.items():
            if key not in oldUsers:
                self.emit_user_event(UserRegistered, user)
            else:
                self.signal_user_changes(oldUsers[key], user)

        for key, user in oldUsers.items():
            if key not in newUsers:
                self.emit_user_event(UserUnregistered, user)

    def signal_user_changes(self, oldUser: User, newUser: User):
        """
            method used by signal_users_changes for signal what changed in one account

                return:
                    None
        """
        if newUser.userCategory != oldUser.userCategory:
            self.emit_user_event(UserCategoryChanged, newUser)

        for rightName in sorted({*oldUser.userAllowedRights, *oldUser.userRefusedRights, *newUser.userAllowedRights, *newUser.userRefusedRights}):
            if self.get_right_state(newUser, rightName) != self.get_right_state(oldUser, rightName):
                self.emit_user_event(UserRightsChanged, newUser, changedUserRightName=rightName, changedUserRightState=self.get_right_state(newUser, rightName))

        # the name of the person is not in the account: the event of UserManager has it
        if newUser.userPersonUuid != oldUser.userPersonUuid:
            state = USER_PERSON_LINKED

            if newUser.userPersonUuid == "":
                state = USER_PERSON_UNLINKED

            self.emit_user_event(UserPersonChanged, newUser, changedUserPersonState=state)

        # an old fingerprint is replaced by a stronger one at the login: the password is the same
        if newUser.userPasswordHash != oldUser.userPasswordHash and PasswordTool.is_password_hash_old(oldUser.userPasswordHash) == False:
            self.emit_user_event(UserPasswordChanged, newUser)

        if newUser.userPinHash != oldUser.userPinHash:
            self.emit_user_event(UserPinChanged if newUser.userHasPin else UserPinRemoved, newUser)

        if newUser.isActive and oldUser.isActive == False:
            self.emit_user_event(UserActivated, newUser)

        if newUser.isActive == False and oldUser.isActive:
            self.emit_user_event(UserDisabled, newUser)

    def get_right_state(self, user: User, rightName: str):
        """
            method used by signal_user_changes for know if an administrator changed a right for a person

                return:
                    str (USER_RIGHT_ALLOWED, USER_RIGHT_REFUSED or USER_RIGHT_DEFAULT)
        """
        state = USER_RIGHT_DEFAULT

        if rightName in user.userRefusedRights:
            state = USER_RIGHT_REFUSED
        elif rightName in user.userAllowedRights:
            state = USER_RIGHT_ALLOWED

        return state

    def signal_sessions_changes(self, oldSessions: dict, newSessions: dict, users: dict):
        """
            method used by check_users for signal the opened sessions, the closed ones, the expired ones, the locked ones and the unlocked ones
            (users: {name key: User}, with the accounts removed since the last check)

                return:
                    None
        """
        for fingerprint, session in newSessions.items():
            if fingerprint not in oldSessions:
                self.emit_user_event(UserLoggedIn, users[UserTool.get_user_name_key(session.userName)])
            elif session.userSessionIsLocked != oldSessions[fingerprint].userSessionIsLocked:
                eventClass = UserSessionUnlocked

                if session.userSessionIsLocked:
                    eventClass = UserSessionLocked

                self.emit_user_event(eventClass, users[UserTool.get_user_name_key(session.userName)])

        for fingerprint, session in oldSessions.items():
            if fingerprint not in newSessions:
                eventClass = UserLoggedOut

                if session.isExpired:
                    eventClass = UserSessionExpired

                self.emit_user_event(eventClass, users[UserTool.get_user_name_key(session.userName)])

    def check_logins(self):
        """
            method used for signal the repeated wrong passwords: the manager started a pause, or made it longer after a new error

                return:
                    bool (False if a pause is in progress)
        """
        with self._monitorLock:
            pauses = self.userManager.get_login_pauses()
            signaledPauses = self._signaledPauses
            self._signaledPauses = {pause["counter"]: pause["errorCount"] for pause in pauses}

            for pause in pauses:
                if signaledPauses.get(pause["counter"]) != pause["errorCount"]:
                    self.emit_user_event(UserLoginPaused, pause["user"], f"{pause['errorCount']} errors")

        return pauses == []

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events of the monitor
            (imported here and not at the beginning of the file: these events import the class UserMonitor)

                return:
                    dict ({name of the operation: class of the event})
        """
        from classes.events.monitorEvents.userMonitorEvents.userMonitorOperationEvents.userMonitorStarted import UserMonitorStarted
        from classes.events.monitorEvents.userMonitorEvents.userMonitorOperationEvents.userMonitorStopped import UserMonitorStopped
        from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.failedStartUserMonitor import FailedStartUserMonitor
        from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.failedStopUserMonitor import FailedStopUserMonitor
        from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorOperationErrors.failedCheckUsers import FailedCheckUsers

        return {
            "started": UserMonitorStarted,
            "stopped": UserMonitorStopped,
            "failedStart": FailedStartUserMonitor,
            "failedStop": FailedStopUserMonitor,
            "failedCheck": FailedCheckUsers
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the name of the user
            (never an address or a password: the events do not have them)

                return:
                    str
        """
        text = Monitor.get_event_text(self, event)

        if self.check_attribute_type_conformity(event, UserEvent) and event.targetUserName != "":
            text = f"{event.event}: {event.targetUserName}"

            if event.subEvent != "":
                text = f"{text} ({event.subEvent})"

        return text

    def emit_user_event(self, eventClass, user: User = None, subEvent: str = "", **values):
        """
            method used for create an event about a user and emit it
            (user: None if the name is not the one of an account, some people write their password in place of their name)
            (values: attributes which only exist in this event, for example changedUserRightName)

                return:
                    bool
        """
        event = eventClass(subEvent=subEvent, sourceName=self.sourceName, readOnly=False, **values)

        if user is not None:
            event.set_target_from_user(user)

        return self.emit_event(event)

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{Monitor.__str__(self)}\
                monitorUserCount: {self.monitorUserCount}\n\
                monitorConnectedUserCount: {self.monitorConnectedUserCount}\n")
        else:
            return NOT_CONFORM_TEXT
