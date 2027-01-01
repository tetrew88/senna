"""extra import"""
import math

"""core imports"""
from globalValues import SCENARIO_EDITOR_COLUMN_WIDTH
from globalValues import SCENARIO_EDITOR_MAX_ACTIONS
from globalValues import SCENARIO_EDITOR_ROW_HEIGHT
from globalValues import SCENARIO_EDITOR_TEXTS
from classes.graphics.elements.containers.elementGrid import *
from classes.scenarios.scenario import Scenario
from classes.scenarios.scenarioActions.launchScenarioAction import LaunchScenarioAction
from classes.scenarios.scenarioActions.notificationScenarioAction import NotificationScenarioAction
from classes.scenarios.scenarioActions.scenarioAction import ScenarioAction
from classes.scenarios.scenarioActions.waitScenarioAction import WaitScenarioAction

"""basic values"""
BASIC_DESCRIPTION = "instance of scenario actions editor"
BASIC_CLASS_DESCRIPTION = "card where the user changes the actions of a scenario"

class ScenarioActionsEditor(ElementGrid):
    """
        card where the user changes the actions of a scenario: the list in its order, and buttons for add, remove, raise and lower them:

            example of use:
                editor = ScenarioActionsEditor(elementName="actions", elementColumns=2, readOnly=False)
                editor.set_update_method(manager.update_scenario)
                editor.set_create_method(lambda: [WaitScenarioAction(waitScenarioActionDuration=5, readOnly=False)])
                editor.set_text_method(lambda action: "my text" if isinstance(action, MyAction) else "")
                editor.set_place_method(window.place_elements)
                window.add_element(editor)
                editor.show_scenario(scenario)

            call show_scenario again at each event of the scenario (any thread can do it): what the user has chosen stays chosen
            without scenario, the editor keeps the actions of a new one: get_actions gives them at its creation

            the editor knows nothing of the home automation: the program creates the actions and gives their texts,
            so the scenarios of the music, of the films... use the same editor

            several actions can be chosen: they are removed or moved together, with only one save
            the new actions go after the last chosen one, or at the end


            heritage:
                MainClass
                GraphicElement
                GraphicContainer
                Card
                ElementGrid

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

                elementName: str
                elementArea: list
                elementColumns: int
                elementRows: int
                elementIsVisible: bool
                elementIsEnabled: bool
                containerColumns: int
                containerSpacing: int
                containerColumnWidth: int
                containerRowHeight: int
                containerMaximumRowHeight: int
                cardTitle: str
                cardLightColor: str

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

                actions editor informations:
                    elementName: name of the element, unique in its container (str)
                    elementArea: place of the element in its container, in pixels: [left, top, width, height] (list)
                    elementColumns: number of columns taken by the element in a container with columns (int)
                    elementRows: number of rows taken by the element in a container with columns (int)
                    elementIsVisible: allow to know if the element is drawn (bool)
                    elementIsEnabled: allow to know if the user can touch the element, a disabled element is paler (bool)
                    containerColumns: number of columns, 0 if the elements choose their own place (int)
                    containerSpacing: space between the elements, in pixels (int)
                    containerColumnWidth: smallest width of a column in pixels: on a small screen, the container uses fewer columns (0: always containerColumns) (int)
                    containerRowHeight: smallest height of a row in pixels: on a small screen, the content of a window is then higher than the screen, the finger scrolls it (0: no limit) (int)
                    containerMaximumRowHeight: biggest height of a row in pixels: on a big screen, the elements stay at the top in place of being stretched (0: no limit) (int)
                    cardTitle: title of the card (str)
                    cardLightColor: color of the light in the card (empty: no light) (str)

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
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: ScenarioActionsEditor)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: ScenarioActionsEditor)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: ScenarioActionsEditor)

                text methods:
                    get_text: method used for get a text shown to the user, a daughter can write it again (example: other language) (return: str)
                    get_action_text: method used for get the text of an action: the one of the program, else its name, else its kind (return: str)
                    get_message: method used for get the line under the actions: why they can not be changed, the result of the last change, or what to do (return: str)

                program methods:
                    set_update_method: method used for choose the method called when the user changes the actions: it receives the uuid of the scenario and {"scenarioActions": new list} (return: bool (False if the value is not a method))
                    set_create_method: method used for choose the method called by the button which adds: it returns the list of the new actions, [] if the choices of the user are not complete (return: bool (False if the value is not a method))
                    set_text_method: method used for choose the method which gives the text of an action: it receives the action and returns "" if it does not know it (return: bool (False if the value is not a method))
                    set_place_method: method used for choose the method called when the editor needs more or fewer rows: the window must place its elements again (return: bool (False if the value is not a method))

                scenario methods:
                    show_scenario: method used for choose the scenario shown, and for show its new actions: call it again at each event of the scenario, any thread can do it (return: bool (False if the class is locked or if the value is not a scenario))
                    get_scenario: method used for get the scenario shown (return: Scenario (None if it is a new one))
                    get_actions: method used for get the actions shown, in their order (return: list(ScenarioAction))
                    set_new_actions: method used for choose the actions of the new scenario, example: [] when the program has created it with the old ones (return: bool (False if the class is locked or if an action is not good))
                    can_be_changed: method used for know if the actions can be changed now: a scenario in progress keeps its actions until its end (return: bool)

                choice methods:
                    get_chosen_actions: method used for get the actions chosen by the user, in the order of the scenario (return: list(ScenarioAction))
                    choose_actions: method used for choose actions, the others are left, an unknown uuid is ignored (return: bool (False if the class is locked))
                    choose_page_actions: method called by the list when the user touches a line: the choices of the other pages stay (return: bool (False if the class is locked))
                    choose_all_actions: method called by the button which chooses all the actions, or none if they are all chosen (return: bool (False if the class is locked))
                    is_all_chosen: method used for know if all the actions are chosen (return: bool)

                change methods:
                    change_actions: method used for replace the actions: the ones of the scenario with the method of the program, or the ones of the new scenario (return: bool (False if the change is refused))
                    add_actions: method used for add actions after the last chosen one, or at the end if nothing is chosen (after a chosen one, they become the chosen ones) (return: bool (False if the change is refused))
                    add_created_actions: method called by the button which adds: the program gives the actions (return: bool (False if there is nothing to add, or if the change is refused))
                    remove_chosen_actions: method called by the button which removes the chosen actions (return: bool (False if nothing is chosen, or if the change is refused))
                    move_chosen_actions: method called by the buttons which raise and lower the chosen actions of one place (return: bool (False if nothing can move, or if the change is refused))
                    get_moved_actions: method used for calculate the new order: each chosen action takes one place, the chosen ones stay in the same order (return: list(ScenarioAction))

                place methods:
                    get_columns_count: method used for know how many columns can be shown: never 3, the four buttons would not be aligned (return: int)

                page methods:
                    get_page_actions: method used for get the actions of the page shown (return: list(ScenarioAction))
                    change_page: method called by the buttons of the pages (return: None)
                    show_action: method used for show the page of an action, example: it was moved to the next page (return: None)

                display methods:
                    refresh: method used for show the actions: the elements which already exist are kept, only their content changes (return: None)
                    get_actions_list: method used for get the list of the actions of the page, with their number in the scenario (return: tuple (MultipleChoiceInput, True if the number of lines changed))
                    get_page_elements: method used for get the number of the page and its buttons, when the actions are on several pages (return: list of GraphicElement)
                    get_buttons: method used for get the buttons which change the actions: a button is paler if it has nothing to do (return: list of Button)
                    get_button: method used for get a button: the old one is used again if it exists (return: Button)
                    get_label: method used for get a line of text: the old one is used again if it exists (return: Label)
    """

    # the buttons stay under the list, in their order
    keepsSections = True

    # scenario shown (None: a new one, whose actions are kept here), and methods of the program, never saved
    _scenario = None
    _newActions = ()
    _updateMethod = None
    _createMethod = None
    _textMethod = None
    _placeMethod = None

    # uuids of the chosen actions, page shown (0: first one) and result of the last change, never saved
    _chosenUuids = ()
    _pageNumber = 0
    _resultText = ""

    def __init__(self, cardTitle: str = "", cardLightColor: str = "", containerColumns: int = 4, containerSpacing: int = 12, containerColumnWidth: int = SCENARIO_EDITOR_COLUMN_WIDTH, containerRowHeight: int = SCENARIO_EDITOR_ROW_HEIGHT, containerMaximumRowHeight: int = SCENARIO_EDITOR_ROW_HEIGHT, elementName: str = "", elementArea: list = None, elementColumns: int = 1, elementRows: int = 1, elementIsVisible: bool = True, elementIsEnabled: bool = True, id: int = 0, readOnly: bool = True, classType: str = "ScenarioActionsEditor", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "ScenarioActionsEditor", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            ElementGrid.__init__(self,
                                 cardTitle=cardTitle,
                                 cardLightColor=cardLightColor,
                                 containerColumns=containerColumns,
                                 containerSpacing=containerSpacing,
                                 containerColumnWidth=containerColumnWidth,
                                 containerRowHeight=containerRowHeight,
                                 containerMaximumRowHeight=containerMaximumRowHeight,
                                 elementName=elementName,
                                 elementArea=elementArea,
                                 elementColumns=elementColumns,
                                 elementRows=elementRows,
                                 elementIsVisible=elementIsVisible,
                                 elementIsEnabled=elementIsEnabled,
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

        except Exception as error:
            raise error

    ###methods###
    """text methods"""
    @staticmethod
    def get_text(name: str, *values):
        """
            method used for get a text shown to the user, a daughter can write it again (example: other language)
            (values: put in place of the {} of the text)

                return:
                    str
        """
        return SCENARIO_EDITOR_TEXTS[name].format(*values)

    def get_action_text(self, action: ScenarioAction):
        """
            method used for get the text of an action: the one of the program, else its name, else its kind
            (the content of an action is never shown by the editor: it can be the code of a door)

                return:
                    str
        """
        texts = []

        # a list receives the answer: an error of the program never stops the window
        if self._textMethod is not None:
            QtTool.execute_method(lambda: texts.append(self._textMethod(action)))

        if texts != [] and self.check_attribute_type_conformity(texts[0], str) and texts[0] != "":
            text = texts[0]
        elif action.scenarioActionName != "":
            text = action.scenarioActionName
        elif isinstance(action, WaitScenarioAction):
            text = self.get_text("wait", f"{action.waitScenarioActionDuration:g}")
        elif isinstance(action, LaunchScenarioAction):
            text = self.get_text("launchScenario")
        elif isinstance(action, NotificationScenarioAction):
            text = self.get_text("sendNotification")
        else:
            text = action.className

        if action.isActive == False:
            text = self.get_text("disabled", text)

        return text

    def get_message(self):
        """
            method used for get the line under the actions: why they can not be changed, the result of the last change, or what to do

                return:
                    str
        """
        message = self._resultText

        if self._scenario is not None and self._scenario.scenarioIsRunning:
            message = self.get_text("running")
        elif self.can_be_changed() == False:
            message = self.get_text("locked")
        elif message == "" and len(self._chosenUuids) > 0:
            message = self.get_text("chosen", len(self._chosenUuids))
        elif message == "" and self.get_actions() == []:
            message = self.get_text("noAction")
        elif message == "":
            message = self.get_text("help")

        return message

    """program methods"""
    def set_update_method(self, updateMethod):
        """
            method used for choose the method called when the user changes the actions: it receives the uuid of the scenario and {"scenarioActions": new list}
            (example: update_scenario of ScenarioManager; it returns False if the change is refused)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if updateMethod is None or callable(updateMethod):
            self._updateMethod = updateMethod
            success = True

        return success

    def set_create_method(self, createMethod):
        """
            method used for choose the method called by the button which adds: it returns the list of the new actions, [] if the choices of the user are not complete
            (None: no button, the program uses add_actions)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if createMethod is None or callable(createMethod):
            self._createMethod = createMethod
            success = True

        return success

    def set_text_method(self, textMethod):
        """
            method used for choose the method which gives the text of an action: it receives the action and returns "" if it does not know it

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if textMethod is None or callable(textMethod):
            self._textMethod = textMethod
            success = True

        return success

    def set_place_method(self, placeMethod):
        """
            method used for choose the method called when the editor needs more or fewer rows: the window must place its elements again
            (example: place_elements of GraphicWindow)

                return:
                    bool (False if the value is not a method)
        """
        success = False

        if placeMethod is None or callable(placeMethod):
            self._placeMethod = placeMethod
            success = True

        return success

    """scenario methods"""
    def show_scenario(self, scenario: Scenario = None):
        """
            method used for choose the scenario shown, and for show its new actions: call it again at each event of the scenario, any thread can do it
            (None: the actions of a new scenario, they are kept when another scenario is shown)

                return:
                    bool (False if the class is locked or if the value is not a scenario)
        """
        success = False

        if self.readOnly == False and (scenario is None or self.check_attribute_type_conformity(scenario, Scenario)):
            # only the thread of the window can change the elements
            if QtTool.is_application_created() and QtTool.is_window_thread() == False:
                success = QtTool.call_in_window(self.show_scenario, scenario)
            else:
                # another scenario: the choices of the user were for the old one
                if (scenario is None) != (self._scenario is None) or (scenario is not None and scenario.uuid != self._scenario.uuid):
                    self._chosenUuids = ()
                    self._pageNumber = 0
                    self._resultText = ""

                self._scenario = scenario
                self.refresh()
                success = True

        return success

    def get_scenario(self):
        """
            method used for get the scenario shown

                return:
                    Scenario (None if it is a new one)
        """
        return self._scenario

    def get_actions(self):
        """
            method used for get the actions shown, in their order

                return:
                    list(ScenarioAction)
        """
        actions = list(self._newActions)

        if self._scenario is not None:
            actions = self._scenario.scenarioActions

        return actions

    def set_new_actions(self, actions: list):
        """
            method used for choose the actions of the new scenario, example: [] when the program has created it with the old ones

                return:
                    bool (False if the class is locked or if an action is not good)
        """
        success = False

        if self.readOnly == False and Scenario.check_actions_conformity(actions):
            self._newActions = tuple(actions)
            success = True

            if self._scenario is None:
                self._resultText = ""
                self.refresh()

        return success

    def can_be_changed(self):
        """
            method used for know if the actions can be changed now: a scenario in progress keeps its actions until its end

                return:
                    bool
        """
        return self._scenario is None or (self._updateMethod is not None and self._scenario.readOnly == False and self._scenario.scenarioIsRunning == False)

    """choice methods"""
    def get_chosen_actions(self):
        """
            method used for get the actions chosen by the user, in the order of the scenario

                return:
                    list(ScenarioAction)
        """
        return [action for action in self.get_actions() if action.uuid in self._chosenUuids]

    def choose_actions(self, actionsUuids: list):
        """
            method used for choose actions, the others are left, an unknown uuid is ignored

                return:
                    bool (False if the class is locked)
        """
        success = False

        if self.readOnly == False:
            self._chosenUuids = tuple(action.uuid for action in self.get_actions() if action.uuid in actionsUuids)
            self._resultText = ""
            self.refresh()
            success = True

        return success

    def choose_page_actions(self, actionsUuids: list):
        """
            method called by the list when the user touches a line: the choices of the other pages stay

                return:
                    bool (False if the class is locked)
        """
        pageUuids = [action.uuid for action in self.get_page_actions()]

        return self.choose_actions([uuid for uuid in self._chosenUuids if uuid not in pageUuids] + actionsUuids)

    def choose_all_actions(self):
        """
            method called by the button which chooses all the actions, or none if they are all chosen

                return:
                    bool (False if the class is locked)
        """
        actionsUuids = []

        if self.is_all_chosen() == False:
            actionsUuids = [action.uuid for action in self.get_actions()]

        return self.choose_actions(actionsUuids)

    def is_all_chosen(self):
        """
            method used for know if all the actions are chosen

                return:
                    bool
        """
        return len(self._chosenUuids) > 0 and len(self._chosenUuids) == len(self.get_actions())

    """change methods"""
    def change_actions(self, actions: list, resultText: str):
        """
            method used for replace the actions: the ones of the scenario with the method of the program, or the ones of the new scenario
                - resultText: shown if it is done

                return:
                    bool (False if the change is refused)
        """
        success = False
        answers = []

        if self.readOnly == False and self.can_be_changed():
            if self._scenario is None:
                success = self.set_new_actions(actions)
            else:
                # only one change for several actions, and an error of the program never stops the window
                scenarioUuid = self._scenario.uuid
                QtTool.execute_method(lambda: answers.append(self._updateMethod(scenarioUuid, {"scenarioActions": actions})))
                success = answers != [] and answers[0] is not False

            self._resultText = resultText

            if success == False:
                self._resultText = self.get_text("refused")

            self.refresh()

        return success

    def add_actions(self, actions: list):
        """
            method used for add actions after the last chosen one, or at the end if nothing is chosen (after a chosen one, they become the chosen ones)

                return:
                    bool (False if the change is refused)
        """
        success = False

        if self.check_attribute_type_conformity(actions, list) and actions != []:
            oldActions = self.get_actions()
            chosenUuids = self._chosenUuids
            position = len(oldActions)

            for number, action in enumerate(oldActions, start=1):
                if action.uuid in chosenUuids:
                    position = number

            success = self.change_actions(oldActions[:position] + actions + oldActions[position:], self.get_text("added", len(actions)))

            if success:
                # the next ones will go after these ones
                if len(chosenUuids) > 0:
                    self._chosenUuids = tuple(action.uuid for action in actions)

                self.show_action(actions[0].uuid)

        return success

    def add_created_actions(self):
        """
            method called by the button which adds: the program gives the actions

                return:
                    bool (False if there is nothing to add, or if the change is refused)
        """
        success = False
        answers = []
        QtTool.execute_method(lambda: answers.append(self._createMethod()))

        if answers != [] and self.check_attribute_type_conformity(answers[0], list) and answers[0] != []:
            success = self.add_actions(answers[0])
        else:
            self._resultText = self.get_text("notComplete")
            self.refresh()

        return success

    def remove_chosen_actions(self):
        """
            method called by the button which removes the chosen actions

                return:
                    bool (False if nothing is chosen, or if the change is refused)
        """
        success = False
        count = len(self._chosenUuids)

        if count > 0:
            success = self.change_actions([action for action in self.get_actions() if action.uuid not in self._chosenUuids], self.get_text("removed", count))

        return success

    def move_chosen_actions(self, isRaised: bool):
        """
            method called by the buttons which raise and lower the chosen actions of one place
                - isRaised: True for raise them, False for lower them

                return:
                    bool (False if nothing can move, or if the change is refused)
        """
        success = False
        actions = self.get_actions()
        movedActions = self.get_moved_actions(actions, self._chosenUuids, isRaised)

        # the first action can not be raised: nothing to save
        if movedActions != actions:
            success = self.change_actions(movedActions, self.get_text("moved", len(self._chosenUuids)))
            self.show_action(self._chosenUuids[0])

        return success

    @staticmethod
    def get_moved_actions(actions: list, chosenUuids: list, isRaised: bool):
        """
            method used for calculate the new order: each chosen action takes one place, the chosen ones stay in the same order

                return:
                    list(ScenarioAction)
        """
        movedActions = actions.copy()

        # go down: go up in the list read backwards
        if isRaised == False:
            movedActions.reverse()

        for index in range(1, len(movedActions)):
            if movedActions[index].uuid in chosenUuids and movedActions[index - 1].uuid not in chosenUuids:
                movedActions[index - 1], movedActions[index] = movedActions[index], movedActions[index - 1]

        if isRaised == False:
            movedActions.reverse()

        return movedActions

    """place methods"""
    def get_columns_count(self, width):
        """
            method used for know how many columns can be shown: never 3, the four buttons would not be aligned

                return:
                    int
        """
        columnsCount = ElementGrid.get_columns_count(self, width)

        if columnsCount == 3:
            columnsCount = 2

        return columnsCount

    """page methods"""
    def get_page_actions(self):
        """
            method used for get the actions of the page shown

                return:
                    list(ScenarioAction)
        """
        return self.get_actions()[self._pageNumber * SCENARIO_EDITOR_MAX_ACTIONS:(self._pageNumber + 1) * SCENARIO_EDITOR_MAX_ACTIONS]

    def change_page(self, step: int):
        """
            method called by the buttons of the pages

                return:
                    None
        """
        self._pageNumber = max(0, self._pageNumber + step)
        self.refresh()

    def show_action(self, actionUuid: str):
        """
            method used for show the page of an action, example: it was moved to the next page

                return:
                    None
        """
        for number, action in enumerate(self.get_actions()):
            if action.uuid == actionUuid:
                self._pageNumber = number // SCENARIO_EDITOR_MAX_ACTIONS

        self.refresh()

    """display methods"""
    def refresh(self):
        """
            method used for show the actions: the elements which already exist are kept, only their content changes

                return:
                    None
        """
        oldElements = self.get_elements()
        actions = self.get_actions()
        pagesCount = max(1, math.ceil(len(actions) / SCENARIO_EDITOR_MAX_ACTIONS))
        # an action can disappear, and be the only one of the last page
        self._chosenUuids = tuple(action.uuid for action in actions if action.uuid in self._chosenUuids)
        self._pageNumber = min(self._pageNumber, pagesCount - 1)
        title = self.get_text("newScenario")

        if self._scenario is not None:
            title = self.get_text("scenario", self._scenario.scenarioName)

        self.change_element(self, "cardTitle", title)
        elements = []
        isDifferent = False

        if actions != []:
            actionsList, isDifferent = self.get_actions_list(oldElements)
            elements.append(actionsList)

        elements += self.get_page_elements(oldElements, pagesCount)
        elements.append(self.get_label(oldElements, "message", self.get_message(), self.containerColumns))
        elements += self.get_buttons(oldElements)

        if [element.elementName for element in elements] != list(oldElements):
            self.replace_elements(elements)
            isDifferent = True
        elif isDifferent:
            self.place_elements()

        if isDifferent:
            QtTool.execute_method(self._placeMethod)

    def get_actions_list(self, oldElements: dict):
        """
            method used for get the list of the actions of the page, with their number in the scenario

                return:
                    tuple (MultipleChoiceInput, True if the number of lines changed)
        """
        firstNumber = self._pageNumber * SCENARIO_EDITOR_MAX_ACTIONS + 1
        actions = self.get_page_actions()
        choices = [{"value": action.uuid, "name": f"{number}. {self.get_action_text(action)}"} for number, action in enumerate(actions, start=firstNumber)]
        actionsList = oldElements.get("actions")

        if actionsList is None:
            actionsList = GraphicElement.get_element_class("MultipleChoiceInput")(elementName="actions", elementColumns=self.containerColumns, readOnly=False)
            actionsList.set_change_method(self.choose_page_actions)

        isDifferent = len(actionsList.inputChoices) != len(choices)
        self.change_element(actionsList, "inputChoices", choices)
        self.change_element(actionsList, "chosenValues", [action.uuid for action in actions if action.uuid in self._chosenUuids])
        self.change_element(actionsList, "elementIsEnabled", self.can_be_changed())

        return (actionsList, isDifferent)

    def get_page_elements(self, oldElements: dict, pagesCount: int):
        """
            method used for get the number of the page and its buttons, when the actions are on several pages

                return:
                    list of GraphicElement
        """
        elements = []

        if pagesCount > 1:
            elements.append(self.get_label(oldElements, "page", self.get_text("page", self._pageNumber + 1, pagesCount), 2))

            for name, step in [("previous", -1), ("next", 1)]:
                elements.append(self.get_button(oldElements, name, lambda buttonName, step=step: self.change_page(step), 0 <= self._pageNumber + step < pagesCount))

        return elements

    def get_buttons(self, oldElements: dict):
        """
            method used for get the buttons which change the actions: a button is paler if it has nothing to do

                return:
                    list of Button
        """
        canBeChanged = self.can_be_changed()
        haveChoice = canBeChanged and len(self._chosenUuids) > 0
        elements = []

        if self._createMethod is not None:
            button = self.get_button(oldElements, "add", lambda buttonName: self.add_created_actions(), canBeChanged)
            self.change_element(button, "elementColumns", self.containerColumns)
            self.change_element(button, "buttonIsMain", True)
            elements.append(button)

        elements.append(self.get_button(oldElements, "remove", lambda buttonName: self.remove_chosen_actions(), haveChoice))
        elements.append(self.get_button(oldElements, "raise", lambda buttonName: self.move_chosen_actions(True), haveChoice))
        elements.append(self.get_button(oldElements, "lower", lambda buttonName: self.move_chosen_actions(False), haveChoice))
        button = self.get_button(oldElements, "chooseAll", lambda buttonName: self.choose_all_actions(), canBeChanged and self.get_actions() != [])
        textName = "chooseAll"

        if self.is_all_chosen():
            textName = "chooseNothing"

        self.change_element(button, "inputText", self.get_text(textName))
        elements.append(button)

        return elements

    def get_button(self, oldElements: dict, name: str, method, isEnabled: bool):
        """
            method used for get a button: the old one is used again if it exists

                return:
                    Button
        """
        button = oldElements.get(name)

        if button is None:
            button = GraphicElement.get_element_class("Button")(elementName=name, inputText=self.get_text(name), readOnly=False)
            button.set_change_method(method)

        self.change_element(button, "elementIsEnabled", isEnabled)

        return button

    def get_label(self, oldElements: dict, name: str, text: str, columns: int):
        """
            method used for get a line of text: the old one is used again if it exists

                return:
                    Label
        """
        label = oldElements.get(name)

        if label is None:
            label = GraphicElement.get_element_class("Label")(elementName=name, labelColor="quietText", elementColumns=columns, readOnly=False)

        self.change_element(label, "displayText", text)

        return label
