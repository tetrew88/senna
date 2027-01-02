"""core imports"""
from globalValues import HOME_LINE_HEIGHT
from globalValues import HOME_MINIMUM_LINE_HEIGHT
from globalValues import MAX_PERSON_TEXT_LENGTH
from classes.graphics.elements.inputs.choiceInput import ChoiceInput
from classes.mainClass import *

"""basic values"""
BASIC_DESCRIPTION = "instance of interface pages"
BASIC_CLASS_DESCRIPTION = "mother of the groups of pages added to the graphic interface"

class InterfacePages(MainClass):
    """
        mother of the groups of pages added to the graphic interface

            a group of pages has its own file: the interface stays readable, and a system adds its pages without changing the ones of the core
                1. write a daughter, with get_page_methods and get_page_state
                2. write get_pages_groups again in the daughter of GraphicInterfaceApplication, and add it
                3. add the names of the pages to its window (see create_window), and their rights to get_pages_rights

            example: PersonPages

            heritage:
                MainClass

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: InterfacePages)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: InterfacePages)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: InterfacePages)

                application methods:
                    start: method used for choose the interface which shows the pages (return: bool (False if it is not an interface))
                    get_application: method used by the daughters for use the interface: its window, its texts, its rights (return: GraphicInterfaceApplication (None before start))

                methods written again by the daughters:
                    get_page_methods: method used for get the method which creates each page (the names of the pages are in HOME_PAGES) (return: dict ({name of the page: method}))
                    get_page_state: method used for know if a page must be created again: all the values that it shows (return: list)
                    get_replacement_page: method used for know which page must be shown in place of this one, if what it shows was removed (return: str ("" if the page can be shown))

                form methods:
                    create_form: method used for create a card with one field by line: its text on the left, its value on the right (return: ElementGrid)
                    add_field: method used for add a field to a form, after its text (return: None)
                    add_text_field: method used for add a field where the user writes a text (return: None)
                    add_choice_field: method used for add a field where the user touches a choice (return: None)
                    read_written_text: method used for read a field of the page shown, and keep its text if it is refused (return: str)
                    forget_written_texts: method used when the texts are accepted, or when another page is shown (return: None)
    """

    def __init__(self, id: int = 0, readOnly: bool = True, classType: str = "InterfacePages", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "InterfacePages", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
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


            # values which only exist in the current program, never saved
            self._application = None
            # texts written by the user and not accepted yet: {name of the field: text}
            self._writtenTexts = {}

        except Exception as error:
            raise error

    ###methods###
    """application methods"""
    def start(self, application):
        """
            method used for choose the interface which shows the pages

                return:
                    bool (False if it is not an interface)
        """
        success = False

        # not imported at the beginning: the interface imports its pages
        if self.readOnly == False and hasattr(application, "get_page_methods") and hasattr(application, "create_list"):
            self._application = application
            success = True

        return success

    def get_application(self):
        """
            method used by the daughters for use the interface: its window, its texts, its rights

                return:
                    GraphicInterfaceApplication (None before start)
        """
        return self._application

    """methods written again by the daughters"""
    def get_page_methods(self):
        """
            method used for get the method which creates each page (the names of the pages are in HOME_PAGES)

                return:
                    dict ({name of the page: method})
        """
        return {}

    def get_page_state(self, page: str):
        """
            method used for know if a page must be created again: all the values that it shows

                return:
                    list
        """
        return []

    def get_replacement_page(self, page: str):
        """
            method used for know which page must be shown in place of this one, if what it shows was removed

                return:
                    str ("" if the page can be shown)
        """
        return ""

    """form methods"""
    def create_form(self, name: str, title: str):
        """
            method used for create a card with one field by line: its text on the left, its value on the right

                return:
                    ElementGrid
        """
        application = self.get_application()

        return application.create("ElementGrid", name, cardTitle=title, containerColumns=2, containerSpacing=8, containerRowHeight=HOME_MINIMUM_LINE_HEIGHT, containerMaximumRowHeight=HOME_LINE_HEIGHT, elementColumns=application.get_window().containerColumns)

    def add_field(self, form, name: str, text: str, field):
        """
            method used for add a field to a form, after its text

                return:
                    None
        """
        label = self.get_application().create("Label", f"{name}Text", displayText=text)

        # the choices need several lines: they are under their text, in all the width of the form
        if self.check_attribute_type_conformity(field, ChoiceInput):
            label.elementColumns = form.containerColumns
            field.elementColumns = form.containerColumns

        form.add_element(label)
        form.add_element(field)

    def add_text_field(self, form, name: str, text: str, value: str, maximumLength: int = MAX_PERSON_TEXT_LENGTH):
        """
            method used for add a field where the user writes a text
            (a text refused just before comes back: the user corrects it, he does not write everything again)

                return:
                    None
        """
        value = self._writtenTexts.get(name, value)
        self.add_field(form, name, text, self.get_application().create("TextInput", name, inputValue=value, inputMaxLength=max(maximumLength, len(value))))

    def add_choice_field(self, form, name: str, text: str, value, choices: dict, method=None):
        """
            method used for add a field where the user touches a choice
            (choices: {value: text shown}, method: called with the value, None if a button saves the form)

                return:
                    None
        """
        field = self.get_application().create("ChoiceInput", name, inputChoices=[{"value": choice, "name": choiceText} for choice, choiceText in choices.items()], choiceValue=value)

        if method is not None:
            field.set_change_method(method)

        self.add_field(form, name, text, field)

    def read_written_text(self, name: str):
        """
            method used for read a field of the page shown, and keep its text if it is refused

                return:
                    str
        """
        text = self.get_application().get_field_text(name).strip()
        self._writtenTexts[name] = text

        return text

    def forget_written_texts(self):
        """
            method used when the texts are accepted, or when another page is shown

                return:
                    None
        """
        self._writtenTexts = {}
