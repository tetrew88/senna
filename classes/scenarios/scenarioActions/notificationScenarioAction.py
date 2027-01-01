"""core imports"""
from globalValues import NOTIFICATION_LEVEL_INFORMATION
from globalValues import NOTIFICATION_LEVELS
from globalValues import NOTIFICATION_MANAGER
from globalValues import SCENARIO_FAILURE_NO_NOTIFICATION_MANAGER
from globalValues import SCENARIO_FAILURE_NOTIFICATION_NOT_SENT
from classes.notifications.notification import Notification
from classes.scenarios.scenarioActions.scenarioAction import *

"""basic values"""
BASIC_DESCRIPTION = "instance of notification scenario action"
BASIC_CLASS_DESCRIPTION = "class which describes a notification sent by a scenario"

class NotificationScenarioAction(ScenarioAction):
    """
        class which describes a notification sent by a scenario

            the program gives its manager to the scenarios, with the name NOTIFICATION_MANAGER: see add_program_manager of ScenarioManager
            the notification has the name of the scenario as sender
            the text is never in an event, like the one of a notification

            example:
                scenarioManager.add_program_manager(NOTIFICATION_MANAGER, notificationManager)
                action = NotificationScenarioAction(notificationScenarioActionTitle="Mouvement détecté", notificationScenarioActionText="Dans le couloir", readOnly=False)

            heritage:
                MainClass
                ScenarioAction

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

                scenarioActionName: str

                notificationScenarioActionTitle: str
                notificationScenarioActionText: str
                notificationScenarioActionLevel: str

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

                scenario action informations:
                    scenarioActionName: name of the action, chosen by the user, "" if it is unknown (str)

                notification informations:
                    notificationScenarioActionTitle: short text of the message, nothing is sent without it (str)
                    notificationScenarioActionText: details of the message (str)
                    notificationScenarioActionLevel: importance of the message (str: information, good, warning, error)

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

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    get_hidden_attributes_names: method used for get the names of the attributes which are never written in an event (return: list(str))
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: NotificationScenarioAction)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: NotificationScenarioAction)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: NotificationScenarioAction)

                check methods:
                    check_notificationScenarioActionTitle_conformity: method used for check the conformity of the notificationScenarioActionTitle attribute (return: bool)
                    check_notificationScenarioActionText_conformity: method used for check the conformity of the notificationScenarioActionText attribute (return: bool)
                    check_notificationScenarioActionLevel_conformity: method used for check the conformity of the notificationScenarioActionLevel attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                execution methods:
                    execute: method used for send the notification (return: list(dict) ([] if it was sent))

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, notificationScenarioActionTitle: str = "", notificationScenarioActionText: str = "", notificationScenarioActionLevel: str = NOTIFICATION_LEVEL_INFORMATION, scenarioActionName: str = "", id: int = 0, readOnly: bool = True, classType: str = "NotificationScenarioAction", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "NotificationScenarioAction", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ScenarioAction.__init__(self,
                                    scenarioActionName=scenarioActionName,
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

            if notificationScenarioActionTitle == "" or Notification.check_name_conformity(notificationScenarioActionTitle):
                if Notification.check_text_conformity(notificationScenarioActionText):
                    if notificationScenarioActionLevel in NOTIFICATION_LEVELS:
                        self._notificationScenarioActionTitle = notificationScenarioActionTitle
                        self._notificationScenarioActionText = notificationScenarioActionText
                        self._notificationScenarioActionLevel = notificationScenarioActionLevel
                    else:
                        raise TypeError("notificationScenarioActionLevel must be one of NOTIFICATION_LEVELS")
                else:
                    raise TypeError("notificationScenarioActionText must be a text of 500 characters maximum")
            else:
                raise TypeError("notificationScenarioActionTitle must be a short text without invisible character")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def get_hidden_attributes_names():
        """
            method used for get the names of the attributes which are never written in an event: the text can be private

                return:
                    list(str)
        """
        return ScenarioAction.get_hidden_attributes_names() + ["notificationScenarioActionText"]

    ###Properties###
    @property
    def notificationScenarioActionTitle(self):
        return self._notificationScenarioActionTitle

    @notificationScenarioActionTitle.setter
    def notificationScenarioActionTitle(self, value):
        if self.readOnly == False:
            if value == "" or Notification.check_name_conformity(value):
                self._notificationScenarioActionTitle = value
                self.update_update_informations()
            else:
                raise TypeError("notificationScenarioActionTitle must be a short text without invisible character")
        else:
            raise PermissionError("readOnly class")

    @property
    def notificationScenarioActionText(self):
        return self._notificationScenarioActionText

    @notificationScenarioActionText.setter
    def notificationScenarioActionText(self, value):
        if self.readOnly == False:
            if Notification.check_text_conformity(value):
                self._notificationScenarioActionText = value
                self.update_update_informations()
            else:
                raise TypeError("notificationScenarioActionText must be a text of 500 characters maximum")
        else:
            raise PermissionError("readOnly class")

    @property
    def notificationScenarioActionLevel(self):
        return self._notificationScenarioActionLevel

    @notificationScenarioActionLevel.setter
    def notificationScenarioActionLevel(self, value):
        if self.readOnly == False:
            if value in NOTIFICATION_LEVELS:
                self._notificationScenarioActionLevel = value
                self.update_update_informations()
            else:
                raise TypeError("notificationScenarioActionLevel must be one of NOTIFICATION_LEVELS")
        else:
            raise PermissionError("readOnly class")

    ###methods###
    """check methods"""
    def check_notificationScenarioActionTitle_conformity(self):
        """
            method used for check the notificationScenarioActionTitle attribute conformity

                return:
                    bool
        """
        notificationScenarioActionTitleIsConform = False

        if self.notificationScenarioActionTitle == "" or Notification.check_name_conformity(self.notificationScenarioActionTitle):
            notificationScenarioActionTitleIsConform = True

        return notificationScenarioActionTitleIsConform

    def check_notificationScenarioActionText_conformity(self):
        """
            method used for check the notificationScenarioActionText attribute conformity

                return:
                    bool
        """
        notificationScenarioActionTextIsConform = False

        if Notification.check_text_conformity(self.notificationScenarioActionText):
            notificationScenarioActionTextIsConform = True

        return notificationScenarioActionTextIsConform

    def check_notificationScenarioActionLevel_conformity(self):
        """
            method used for check the notificationScenarioActionLevel attribute conformity

                return:
                    bool
        """
        notificationScenarioActionLevelIsConform = False

        if self.notificationScenarioActionLevel in NOTIFICATION_LEVELS:
            notificationScenarioActionLevelIsConform = True

        return notificationScenarioActionLevelIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if ScenarioAction.check_attributes_conformity(self):
            if (self.check_notificationScenarioActionTitle_conformity()
                    and self.check_notificationScenarioActionText_conformity()
                    and self.check_notificationScenarioActionLevel_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """execution methods"""
    def execute(self, scenario, programManagers):
        """
            method used for send the notification with the NotificationManager of the program

                return:
                    list(dict) ([] if it was sent)
        """
        failures = []
        notificationManager = programManagers.get(NOTIFICATION_MANAGER)

        if notificationManager is None:
            failures.append(self.create_failure(SCENARIO_FAILURE_NO_NOTIFICATION_MANAGER))
        elif notificationManager.notify(self.notificationScenarioActionTitle, self.notificationScenarioActionText, self.notificationScenarioActionLevel, scenario.scenarioName) == False:
            failures.append(self.create_failure(SCENARIO_FAILURE_NOTIFICATION_NOT_SENT))

        return failures

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "notificationScenarioActionTitle":
                        self.notificationScenarioActionTitle = updateData[key]
                        success = True

                    elif key == "notificationScenarioActionText":
                        self.notificationScenarioActionText = updateData[key]
                        success = True

                    elif key == "notificationScenarioActionLevel":
                        self.notificationScenarioActionLevel = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if ScenarioAction.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type the class in dict

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = ScenarioAction.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'notificationScenarioActionTitle': self.notificationScenarioActionTitle,
                    'notificationScenarioActionText': self.notificationScenarioActionText,
                    'notificationScenarioActionLevel': self.notificationScenarioActionLevel
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.notificationScenarioActionTitle = data['notificationScenarioActionTitle']
                    self.notificationScenarioActionText = data['notificationScenarioActionText']
                    self.notificationScenarioActionLevel = data['notificationScenarioActionLevel']

                    if ScenarioAction.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{ScenarioAction.__str__(self)}\
                notificationScenarioActionTitle: {self.notificationScenarioActionTitle}\n\
                notificationScenarioActionText: {self.notificationScenarioActionText}\n\
                notificationScenarioActionLevel: {self.notificationScenarioActionLevel}\n")
        else:
            return NOT_CONFORM_TEXT
