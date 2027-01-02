"""extra import"""
import copy

"""core imports"""
from globalValues import BASIC_THEME_NAME
from globalValues import GRAPHIC_ERROR_PERCENTAGE
from globalValues import GRAPHIC_THEME_COLORS
from globalValues import GRAPHIC_THEME_FONTS
from globalValues import GRAPHIC_THEME_OPTIONS
from globalValues import GRAPHIC_THEME_SIZES
from globalValues import GRAPHIC_WARNING_PERCENTAGE
from classes.mainClass import *
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.tools.qtTools.qtTool import QtTool

"""basic values"""
BASIC_DESCRIPTION = "instance of graphic theme"
BASIC_CLASS_DESCRIPTION = "class which describes the appearance of the windows of senna"

class GraphicTheme(MainClass):
    """
        class which describes the appearance of the windows of senna: colors, fonts, sizes and decorations:

            example of use:
                theme = GraphicTheme()
                theme.get_color("accent") -> "#ff8a3d"

            the user changes the appearance without code: a json file which only contains the values to change
                {"themeColors": {"accent": "#2fd6f7"}, "themeSizes": {"radius": 5}}

                theme = GraphicTheme(readOnly=False)
                theme.load_theme("myTheme.json")

            a mod changes the basic values: its class is a daughter with the same name
                from classes.graphics.graphicTheme import GraphicTheme as SennaGraphicTheme

                class GraphicTheme(SennaGraphicTheme):
                    @staticmethod
                    def get_basic_colors():
                        return {**SennaGraphicTheme.get_basic_colors(), "accent": "#2fd6f7"}

                in on_enable: self.register_class(GraphicTheme, replaceClass=True)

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

                themeName: str
                themeColors: dict
                themeFonts: dict
                themeSizes: dict
                themeOptions: dict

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

                theme informations (the names of the values are in the graphic theme values of globalValues):
                    themeName: name of the theme (str)
                    themeColors: colors of the theme (dict ({name: "#rrggbb"}))
                    themeFonts: fonts of the theme, by order of preference (dict ({name: list of str}))
                    themeSizes: sizes of the theme, in pixels (dict ({name: number}))
                    themeOptions: decorations of the theme (dict ({name: bool}))
                    themeAccent: main color of the theme, the color "accent" of themeColors (str) (readonly)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: GraphicTheme)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: GraphicTheme)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: GraphicTheme)
                    get_basic_name: method used for get the name of the theme if nothing is given to the __init__: a mod can write it again in its daughter (return: str)
                    get_basic_colors: method used for get the colors which are not given to the __init__: a mod can write it again in its daughter (return: dict)
                    get_basic_fonts: method used for get the fonts which are not given to the __init__: a mod can write it again in its daughter (return: dict)
                    get_basic_sizes: method used for get the sizes which are not given to the __init__: a mod can write it again in its daughter (return: dict)
                    get_basic_options: method used for get the decorations which are not given to the __init__: a mod can write it again in its daughter (return: dict)
                    check_values_conformity: method used by the class for check if a value is a dict: its keys are names, and each of its values is accepted by the checkMethod (return: bool)
                    check_theme_size_conformity: method used for check if a value is a size of a theme: a positive number, or 0 (example: no rounded corners) (return: bool)
                    check_theme_font_conformity: method used for check if a value is a list of names of fonts (return: bool)
                    check_theme_option_conformity: method used for check if a value is a decoration: True or False (return: bool)

                check methods:
                    check_themeName_conformity: method used for check the themeName attribute conformity (return: bool)
                    check_themeColors_conformity: method used for check the themeColors attribute conformity (return: bool)
                    check_themeFonts_conformity: method used for check the themeFonts attribute conformity (return: bool)
                    check_themeSizes_conformity: method used for check the themeSizes attribute conformity (return: bool)
                    check_themeOptions_conformity: method used for check the themeOptions attribute conformity (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                get methods:
                    get_color: method used for get a color of the theme (example: "accent") (return: str (color of the text if the name is unknown: the element stays visible))
                    get_level_color: method used for get the color of a usage: normal, then warning, then error (see GRAPHIC_WARNING_PERCENTAGE) (return: str)
                    get_font_families: method used for get the fonts of the theme, by order of preference (example: "title") (return: list (fonts of the text if the name is unknown))
                    get_size: method used for get a size of the theme, in pixels (example: "radius") (return: int or float (0 if the name is unknown))
                    is_option_enabled: method used for know if a decoration is asked by the theme (example: "shadow") (return: bool (False if the name is unknown))

                file methods:
                    save_theme: method used for write the theme in a json file, easy to modify by the user (return: bool)
                    load_theme: method used for read the theme in a json file: the values which are not in the file do not change (return: bool (False if the class is locked, if the file is not found or if a value is not conform))
                    get_theme_values: method used for get only the values of the theme, without the informations of the class (return: dict)

                update methods:
                    update: method used for update the class from a dict: the keys are the names of the attributes, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: method used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: method used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: method used for get the text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, themeName: str = None, themeColors: dict = None, themeFonts: dict = None, themeSizes: dict = None, themeOptions: dict = None, id: int = 0, readOnly: bool = True, classType: str = "GraphicTheme", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "GraphicTheme", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            # None: the basic values are taken, a dict written in the parameters would be shared by all the instances
            if themeName is None:
                themeName = self.get_basic_name()
            if themeColors is None:
                themeColors = {}
            if themeFonts is None:
                themeFonts = {}
            if themeSizes is None:
                themeSizes = {}
            if themeOptions is None:
                themeOptions = {}

            if self.check_attribute_type_conformity(themeName, str):
                if self.check_values_conformity(themeColors, QtTool.check_color_conformity):
                    if self.check_values_conformity(themeFonts, GraphicTheme.check_theme_font_conformity):
                        if self.check_values_conformity(themeSizes, GraphicTheme.check_theme_size_conformity):
                            if self.check_values_conformity(themeOptions, GraphicTheme.check_theme_option_conformity):
                                # the names which are not given take the basic values
                                self._themeName = themeName
                                self._themeColors = {**self.get_basic_colors(), **themeColors}
                                self._themeFonts = {**self.get_basic_fonts(), **copy.deepcopy(themeFonts)}
                                self._themeSizes = {**self.get_basic_sizes(), **themeSizes}
                                self._themeOptions = {**self.get_basic_options(), **themeOptions}
                            else:
                                raise TypeError("themeOptions must be a dict of bool")
                        else:
                            raise TypeError("themeSizes must be a dict of positive numbers")
                    else:
                        raise TypeError("themeFonts must be a dict of lists of names of fonts")
                else:
                    raise TypeError("themeColors must be a dict of colors: #rrggbb")
            else:
                raise TypeError("themeName must be str")

        except Exception as error:
            raise error

    ###static methods###
    """basic values methods"""
    @staticmethod
    def get_basic_name():
        """
            method used for get the name of the theme if nothing is given to the __init__: a mod can write it again in its daughter

                return:
                    str
        """
        return BASIC_THEME_NAME

    @staticmethod
    def get_basic_colors():
        """
            method used for get the colors which are not given to the __init__: a mod can write it again in its daughter

                return:
                    dict
        """
        return GRAPHIC_THEME_COLORS.copy()

    @staticmethod
    def get_basic_fonts():
        """
            method used for get the fonts which are not given to the __init__: a mod can write it again in its daughter

                return:
                    dict
        """
        return copy.deepcopy(GRAPHIC_THEME_FONTS)

    @staticmethod
    def get_basic_sizes():
        """
            method used for get the sizes which are not given to the __init__: a mod can write it again in its daughter

                return:
                    dict
        """
        return GRAPHIC_THEME_SIZES.copy()

    @staticmethod
    def get_basic_options():
        """
            method used for get the decorations which are not given to the __init__: a mod can write it again in its daughter

                return:
                    dict
        """
        return GRAPHIC_THEME_OPTIONS.copy()

    """check values methods"""
    @staticmethod
    def check_values_conformity(values: dict, checkMethod):
        """
            method used by the class for check if a value is a dict: its keys are names, and each of its values is accepted by the checkMethod

                return:
                    bool
        """
        valuesAreConform = False

        if MainClass.check_attribute_type_conformity(values, dict):
            if all(MainClass.check_attribute_type_conformity(name, str) and name != "" for name in values.keys()):
                valuesAreConform = all(checkMethod(value) for value in values.values())

        return valuesAreConform

    @staticmethod
    def check_theme_size_conformity(size):
        """
            method used for check if a value is a size of a theme: a positive number, or 0 (example: no rounded corners)

                return:
                    bool
        """
        return QtTool.check_number_conformity(size) and size >= 0

    @staticmethod
    def check_theme_font_conformity(families: list):
        """
            method used for check if a value is a list of names of fonts

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(families, list) and all(MainClass.check_attribute_type_conformity(family, str) for family in families)

    @staticmethod
    def check_theme_option_conformity(option: bool):
        """
            method used for check if a value is a decoration: True or False

                return:
                    bool
        """
        return MainClass.check_attribute_type_conformity(option, bool)

    ###Properties###
    @property
    def themeName(self):
        return self._themeName

    @themeName.setter
    def themeName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._themeName = value
                self.update_update_informations()
            else:
                raise TypeError("themeName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def themeColors(self):
        # copy: the dict can not be modified from the outside
        return copy.deepcopy(self._themeColors)

    @themeColors.setter
    def themeColors(self, value):
        if self.readOnly == False:
            if self.check_values_conformity(value, QtTool.check_color_conformity):
                # the names which are not given take the basic values
                self._themeColors = {**self.get_basic_colors(), **copy.deepcopy(value)}
                self.update_update_informations()
            else:
                raise TypeError("themeColors must be a dict of colors: #rrggbb")
        else:
            raise PermissionError("readOnly class")

    @property
    def themeFonts(self):
        # copy: the dict can not be modified from the outside
        return copy.deepcopy(self._themeFonts)

    @themeFonts.setter
    def themeFonts(self, value):
        if self.readOnly == False:
            if self.check_values_conformity(value, GraphicTheme.check_theme_font_conformity):
                # the names which are not given take the basic values
                self._themeFonts = {**self.get_basic_fonts(), **copy.deepcopy(value)}
                self.update_update_informations()
            else:
                raise TypeError("themeFonts must be a dict of lists of names of fonts")
        else:
            raise PermissionError("readOnly class")

    @property
    def themeSizes(self):
        # copy: the dict can not be modified from the outside
        return copy.deepcopy(self._themeSizes)

    @themeSizes.setter
    def themeSizes(self, value):
        if self.readOnly == False:
            if self.check_values_conformity(value, GraphicTheme.check_theme_size_conformity):
                # the names which are not given take the basic values
                self._themeSizes = {**self.get_basic_sizes(), **copy.deepcopy(value)}
                self.update_update_informations()
            else:
                raise TypeError("themeSizes must be a dict of positive numbers")
        else:
            raise PermissionError("readOnly class")

    @property
    def themeOptions(self):
        # copy: the dict can not be modified from the outside
        return copy.deepcopy(self._themeOptions)

    @themeOptions.setter
    def themeOptions(self, value):
        if self.readOnly == False:
            if self.check_values_conformity(value, GraphicTheme.check_theme_option_conformity):
                # the names which are not given take the basic values
                self._themeOptions = {**self.get_basic_options(), **copy.deepcopy(value)}
                self.update_update_informations()
            else:
                raise TypeError("themeOptions must be a dict of bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def themeAccent(self):
        return self.get_color("accent")

    @themeAccent.setter
    def themeAccent(self, value):
        raise PermissionError("themeAccent is a readonly property")

    ###methods###
    """check methods"""
    def check_themeName_conformity(self):
        """
            method used for check the themeName attribute conformity

                return:
                    bool
        """
        themeNameIsConform = False

        if self.check_attribute_type_conformity(self.themeName, str):
            themeNameIsConform = True

        return themeNameIsConform

    def check_themeColors_conformity(self):
        """
            method used for check the themeColors attribute conformity

                return:
                    bool
        """
        themeColorsIsConform = False

        if self.check_values_conformity(self._themeColors, QtTool.check_color_conformity):
            themeColorsIsConform = True

        return themeColorsIsConform

    def check_themeFonts_conformity(self):
        """
            method used for check the themeFonts attribute conformity

                return:
                    bool
        """
        themeFontsIsConform = False

        if self.check_values_conformity(self._themeFonts, GraphicTheme.check_theme_font_conformity):
            themeFontsIsConform = True

        return themeFontsIsConform

    def check_themeSizes_conformity(self):
        """
            method used for check the themeSizes attribute conformity

                return:
                    bool
        """
        themeSizesIsConform = False

        if self.check_values_conformity(self._themeSizes, GraphicTheme.check_theme_size_conformity):
            themeSizesIsConform = True

        return themeSizesIsConform

    def check_themeOptions_conformity(self):
        """
            method used for check the themeOptions attribute conformity

                return:
                    bool
        """
        themeOptionsIsConform = False

        if self.check_values_conformity(self._themeOptions, GraphicTheme.check_theme_option_conformity):
            themeOptionsIsConform = True

        return themeOptionsIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_themeName_conformity() and self.check_themeColors_conformity()
                    and self.check_themeFonts_conformity() and self.check_themeSizes_conformity()
                    and self.check_themeOptions_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """get methods"""
    def get_color(self, name: str):
        """
            method used for get a color of the theme (example: "accent")

                return:
                    str (color of the text if the name is unknown: the element stays visible)
        """
        return self._themeColors.get(name, self._themeColors["text"])

    def get_level_color(self, percentage):
        """
            method used for get the color of a usage: normal, then warning, then error (see GRAPHIC_WARNING_PERCENTAGE)

                return:
                    str
        """
        color = self.get_color("accent")

        if QtTool.check_number_conformity(percentage):
            if percentage >= GRAPHIC_ERROR_PERCENTAGE:
                color = self.get_color("error")
            elif percentage >= GRAPHIC_WARNING_PERCENTAGE:
                color = self.get_color("warning")

        return color

    def get_font_families(self, name: str = "text"):
        """
            method used for get the fonts of the theme, by order of preference (example: "title")

                return:
                    list (fonts of the text if the name is unknown)
        """
        return self._themeFonts.get(name, self._themeFonts["text"]).copy()

    def get_size(self, name: str):
        """
            method used for get a size of the theme, in pixels (example: "radius")

                return:
                    int or float (0 if the name is unknown)
        """
        return self._themeSizes.get(name, 0)

    def is_option_enabled(self, name: str):
        """
            method used for know if a decoration is asked by the theme (example: "shadow")

                return:
                    bool (False if the name is unknown)
        """
        return self._themeOptions.get(name, False)

    """file methods"""
    def save_theme(self, filePath: str):
        """
            method used for write the theme in a json file, easy to modify by the user

                return:
                    bool
        """
        success = False

        if self.check_conformity():
            success = JsonFileTool.write_json_file(filePath, self.get_theme_values())

        return success

    def load_theme(self, filePath: str):
        """
            method used for read the theme in a json file: the values which are not in the file do not change
            (the class does not change if a value of the file is bad)

                return:
                    bool (False if the class is locked, if the file is not found or if a value is not conform)
        """
        success = False
        data = JsonFileTool.read_json_file(filePath, defaultValue=None)

        if self.readOnly == False and self.check_attribute_type_conformity(data, dict):
            newValues = self.get_theme_values()
            backup = self.__dict__.copy()

            try:
                for key in newValues.keys():
                    if key in data.keys():
                        if key == "themeName":
                            self.themeName = data[key]
                        else:
                            setattr(self, key, {**newValues[key], **data[key]})

                success = True
            except TypeError:
                self.__dict__.update(backup)

        return success

    def get_theme_values(self):
        """
            method used for get only the values of the theme, without the informations of the class

                return:
                    dict
        """
        return {
            'themeName': self.themeName,
            'themeColors': self.themeColors,
            'themeFonts': self.themeFonts,
            'themeSizes': self.themeSizes,
            'themeOptions': self.themeOptions
        }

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
                for key in ["themeName", "themeColors", "themeFonts", "themeSizes", "themeOptions"]:
                    if key in updateData.keys():
                        setattr(self, key, updateData[key])
                        success = True

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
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
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = self.get_theme_values()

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
                    self.themeName = data['themeName']
                    self.themeColors = data['themeColors']
                    self.themeFonts = data['themeFonts']
                    self.themeSizes = data['themeSizes']
                    self.themeOptions = data['themeOptions']

                    if MainClass.from_dict(self, data):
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
            return (f"{MainClass.__str__(self)}\
                themeName: {self.themeName}\n\
                themeColors: {self.themeColors}\n\
                themeFonts: {self.themeFonts}\n\
                themeSizes: {self.themeSizes}\n\
                themeOptions: {self.themeOptions}\n")
        else:
            return NOT_CONFORM_TEXT
