"""core imports"""
from globalValues import GRAPHIC_DARK_TEXT_COLOR
from globalValues import GRAPHIC_LIGHT_TEXT_COLOR
from globalValues import GRAPHIC_NIGHT_BRIGHTNESS
from globalValues import GRAPHIC_READABLE_COLORS
from globalValues import MAX_GRAPHIC_THEME_NAME_LENGTH
from classes.graphics.graphicTheme import GraphicTheme
from classes.tools.qtTools.qtTool import QtTool
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of graphic theme tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a graphic theme tool"

class GraphicThemeTool(Tool):
    """
        class contained all basic information/functinality of a graphic theme tool:

            (it calculates colors and creates themes: it keeps nothing and writes nothing, see GraphicThemeManager)

            example:
                GraphicThemeTool.mix_colors("#000000", "#ffffff", 50)                         # "#808080"
                theme = GraphicThemeTool.create_theme("my theme", "#102030", "#ff8a3d")       # all the colors come from these two ones
                GraphicThemeTool.get_unreadable_colors(theme)                                 # [] : all the texts can be read

            heritage:
                MainClass
                Tool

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

                toolId: int
                toolType: str
                toolName: str
                toolVersion: str
                toolConfig: dict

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

                graphic theme tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str)
                    toolName: name of the tool (str)
                    toolVersion: version of the tool (str)
                    toolConfig: configuration dictionary of the tool (dict)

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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: GraphicThemeTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: GraphicThemeTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: GraphicThemeTool)
                    get_color_values: method used for get the red, the green and the blue of a color (return: tuple (three int from 0 to 255, None if the color is not conform))
                    get_color_text: method used for get the text of a color from its red, its green and its blue (from 0 to 255, a value too small or too big is corrected) (return: str (#rrggbb, "" if a value is not a number))
                    mix_colors: method used for mix two colors (return: str (#rrggbb, "" if a value is not conform))
                    change_brightness: method used for get the same color, darker (example: for the night) (return: str (#rrggbb, "" if a value is not conform))
                    get_luminance: method used for get the light of a color, as the eye sees it: green looks lighter than blue (return: float (from 0 for black to 1 for white, None if the color is not conform))
                    get_contrast: method used for know if a color can be read on another one (see GRAPHIC_TEXT_CONTRAST) (return: float (from 1 for the same color to 21 for black and white, None if a color is not conform))
                    is_light_color: method used for know if a color is light: a dark text is then easier to read on it than a white one (return: bool (False if the color is not conform))
                    get_readable_color: method used for get the color of a text written on another color: dark on a light color, white on a dark color (return: str)

                creation methods:
                    check_theme_name_conformity: method used for check the name of a theme chosen by a user: not empty, not too long, on one line (return: bool)
                    create_colors: method used for create the colors of a theme from two colors: the cards and the lines are between the background and the text (return: dict ({name: color}, {} if a color is not conform. The colors good, warning and error are not in it: they do not change))
                    create_theme: method used for create a theme from two colors: all the other ones are calculated, the texts stay readable (return: GraphicTheme (None if a value is not conform))
                    create_night_theme: method used for create a copy of a theme for the night: black background, and darker colors (return: GraphicTheme (None if a value is not conform))

                read methods:
                    get_unreadable_colors: method used for know if the texts of a theme can be read, before its use (see GRAPHIC_READABLE_COLORS) (return: list (names of the colors of the texts, and of the colors behind them: [("text", "card")], [] if everything can be read, None if it is not a theme))

                file methods:
                    get_theme_changes: method used for get only the values of a theme which are different from the basic theme: the file of the user stays short, and a mod can still change the other ones (return: dict ({} if it is not a conform theme))
                    build_theme: method used for create a theme from the content of a json file: the values which are not in it are the basic ones, the other keys are ignored (return: GraphicTheme (None if a value is not conform))


    """

    def __init__(self, toolId: int = 1, toolType: str = "graphicThemeTool", toolName: str = "GraphicThemeTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "GraphicThemeTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "GraphicThemeTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            Tool.__init__(self,
                          toolId=toolId,
                          toolType=toolType,
                          toolName=toolName,
                          toolVersion=toolVersion,
                          toolConfig=toolConfig,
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

    ###static methods###
    """color methods"""
    @staticmethod
    def get_color_values(color: str):
        """
            method used for get the red, the green and the blue of a color

                return:
                    tuple (three int from 0 to 255, None if the color is not conform)
        """
        values = None

        if QtTool.check_color_conformity(color):
            values = (int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16))

        return values

    @staticmethod
    def get_color_text(red, green, blue):
        """
            method used for get the text of a color from its red, its green and its blue (from 0 to 255, a value too small or too big is corrected)

                return:
                    str (#rrggbb, "" if a value is not a number)
        """
        text = ""

        if all(QtTool.check_number_conformity(value) for value in (red, green, blue)):
            text = "#"

            for value in (red, green, blue):
                text = text + f"{min(255, max(0, round(value))):02x}"

        return text

    @staticmethod
    def mix_colors(firstColor: str, secondColor: str, percentage=50):
        """
            method used for mix two colors
            (percentage: part of the second color, from 0 to 100)

                return:
                    str (#rrggbb, "" if a value is not conform)
        """
        color = ""
        firstValues = GraphicThemeTool.get_color_values(firstColor)
        secondValues = GraphicThemeTool.get_color_values(secondColor)

        if firstValues is not None and secondValues is not None and QtTool.check_opacity_conformity(percentage):
            mixedValues = []

            for firstValue, secondValue in zip(firstValues, secondValues):
                mixedValues.append(firstValue + (secondValue - firstValue) * percentage / 100)

            color = GraphicThemeTool.get_color_text(*mixedValues)

        return color

    @staticmethod
    def change_brightness(color: str, percentage):
        """
            method used for get the same color, darker (example: for the night)
            (percentage: part of the light kept, from 0 to 100)

                return:
                    str (#rrggbb, "" if a value is not conform)
        """
        newColor = ""

        if QtTool.check_opacity_conformity(percentage):
            newColor = GraphicThemeTool.mix_colors("#000000", color, percentage)

        return newColor

    @staticmethod
    def get_luminance(color: str):
        """
            method used for get the light of a color, as the eye sees it: green looks lighter than blue
            (formula of the WCAG, the rules used for readable web sites)

                return:
                    float (from 0 for black to 1 for white, None if the color is not conform)
        """
        luminance = None
        values = GraphicThemeTool.get_color_values(color)

        if values is not None:
            parts = []

            for value in values:
                part = value / 255

                if part <= 0.04045:
                    parts.append(part / 12.92)
                else:
                    parts.append(((part + 0.055) / 1.055) ** 2.4)

            luminance = 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]

        return luminance

    @staticmethod
    def get_contrast(firstColor: str, secondColor: str):
        """
            method used for know if a color can be read on another one (see GRAPHIC_TEXT_CONTRAST)

                return:
                    float (from 1 for the same color to 21 for black and white, None if a color is not conform)
        """
        contrast = None
        firstLuminance = GraphicThemeTool.get_luminance(firstColor)
        secondLuminance = GraphicThemeTool.get_luminance(secondColor)

        if firstLuminance is not None and secondLuminance is not None:
            contrast = (max(firstLuminance, secondLuminance) + 0.05) / (min(firstLuminance, secondLuminance) + 0.05)

        return contrast

    @staticmethod
    def is_light_color(color: str):
        """
            method used for know if a color is light: a dark text is then easier to read on it than a white one

                return:
                    bool (False if the color is not conform)
        """
        isLight = False

        if QtTool.check_color_conformity(color):
            isLight = GraphicThemeTool.get_contrast(color, GRAPHIC_DARK_TEXT_COLOR) > GraphicThemeTool.get_contrast(color, GRAPHIC_LIGHT_TEXT_COLOR)

        return isLight

    @staticmethod
    def get_readable_color(backgroundColor: str):
        """
            method used for get the color of a text written on another color: dark on a light color, white on a dark color

                return:
                    str
        """
        color = GRAPHIC_LIGHT_TEXT_COLOR

        if GraphicThemeTool.is_light_color(backgroundColor):
            color = GRAPHIC_DARK_TEXT_COLOR

        return color

    """creation methods"""
    @staticmethod
    def check_theme_name_conformity(name: str):
        """
            method used for check the name of a theme chosen by a user: not empty, not too long, on one line

                return:
                    bool
        """
        nameIsConform = False

        if GraphicThemeTool.check_attribute_type_conformity(name, str):
            nameIsConform = name.strip() == name and name.isprintable() and 0 < len(name) <= MAX_GRAPHIC_THEME_NAME_LENGTH

        return nameIsConform

    @staticmethod
    def create_colors(backgroundColor: str, accentColor: str):
        """
            method used for create the colors of a theme from two colors: the cards and the lines are between the background and the text

                return:
                    dict ({name: color}, {} if a color is not conform. The colors good, warning and error are not in it: they do not change)
        """
        colors = {}

        if QtTool.check_color_conformity(backgroundColor) and QtTool.check_color_conformity(accentColor):
            text = GraphicThemeTool.get_readable_color(backgroundColor)
            colors = {"background": backgroundColor, "text": text, "accent": accentColor, "accentText": GraphicThemeTool.get_readable_color(accentColor)}

            # part of the text in each color, from the darkest one to the lightest one (the contrary on a light background)
            for name, percentage in (("secondBackground", 4), ("secondCard", 7), ("card", 11), ("line", 20), ("track", 22), ("quietText", 65)):
                colors[name] = GraphicThemeTool.mix_colors(backgroundColor, text, percentage)

            colors["secondAccent"] = GraphicThemeTool.mix_colors(accentColor, text, 40)

        return colors

    @staticmethod
    def create_theme(name: str, backgroundColor: str, accentColor: str):
        """
            method used for create a theme from two colors: all the other ones are calculated, the texts stay readable

                return:
                    GraphicTheme (None if a value is not conform)
        """
        theme = None
        colors = GraphicThemeTool.create_colors(backgroundColor, accentColor)

        if GraphicThemeTool.check_theme_name_conformity(name) and colors != {}:
            # on a light background, the colors of the messages must be darker
            if GraphicThemeTool.is_light_color(backgroundColor):
                for colorName in ("good", "warning", "error"):
                    colors[colorName] = GraphicThemeTool.change_brightness(GraphicTheme.get_basic_colors()[colorName], 50)

            theme = GraphicTheme(themeName=name, themeColors=colors, readOnly=False)

        return theme

    @staticmethod
    def create_night_theme(theme: GraphicTheme, brightness=GRAPHIC_NIGHT_BRIGHTNESS):
        """
            method used for create a copy of a theme for the night: black background, and darker colors
            (a light theme becomes dark: its names do not change)

                return:
                    GraphicTheme (None if a value is not conform)
        """
        nightTheme = None

        if GraphicThemeTool.check_attribute_type_conformity(theme, GraphicTheme) and QtTool.check_opacity_conformity(brightness) and theme.check_conformity():
            accent = theme.get_color("accent")
            # a light theme has dark colors, made for a white background: they would disappear on a black one
            if GraphicThemeTool.is_light_color(theme.get_color("background")):
                accent = GraphicThemeTool.mix_colors(accent, GRAPHIC_LIGHT_TEXT_COLOR, 40)
                colors = GraphicThemeTool.create_colors("#000000", accent) | {name: GraphicTheme.get_basic_colors()[name] for name in ("good", "warning", "error")}
            else:
                colors = theme.themeColors | {"background": "#000000", "secondBackground": "#050506"}

            for name in colors:
                keptBrightness = brightness

                # already quiet during the day: darker, it could not be read
                if name == "quietText":
                    keptBrightness = (brightness + 100) / 2

                colors[name] = GraphicThemeTool.change_brightness(colors[name], keptBrightness)

            # the text written on the main color must stay different from it
            colors["accentText"] = GraphicThemeTool.get_readable_color(colors["accent"])
            nightTheme = GraphicTheme(**(theme.get_theme_values() | {"themeColors": colors, "readOnly": False}))

        return nightTheme

    """read methods"""
    @staticmethod
    def get_unreadable_colors(theme: GraphicTheme):
        """
            method used for know if the texts of a theme can be read, before its use (see GRAPHIC_READABLE_COLORS)

                return:
                    list (names of the colors of the texts, and of the colors behind them: [("text", "card")], [] if everything can be read, None if it is not a theme)
        """
        unreadableColors = None

        if GraphicThemeTool.check_attribute_type_conformity(theme, GraphicTheme):
            unreadableColors = []

            for textName, backgroundName, minimumContrast in GRAPHIC_READABLE_COLORS:
                contrast = GraphicThemeTool.get_contrast(theme.get_color(textName), theme.get_color(backgroundName))

                if contrast is None or contrast < minimumContrast:
                    unreadableColors.append((textName, backgroundName))

        return unreadableColors

    """file methods"""
    @staticmethod
    def get_theme_changes(theme: GraphicTheme):
        """
            method used for get only the values of a theme which are different from the basic theme: the file of the user stays short, and a mod can still change the other ones

                return:
                    dict ({} if it is not a conform theme)
        """
        changes = {}

        if GraphicThemeTool.check_attribute_type_conformity(theme, GraphicTheme) and theme.check_conformity():
            values = theme.get_theme_values()
            basicValues = GraphicTheme().get_theme_values()
            changes["themeName"] = values.pop("themeName")

            for groupName, group in values.items():
                changedGroup = {name: value for name, value in group.items() if name not in basicValues[groupName] or basicValues[groupName][name] != value}

                if changedGroup != {}:
                    changes[groupName] = changedGroup

        return changes

    @staticmethod
    def build_theme(values: dict):
        """
            method used for create a theme from the content of a json file: the values which are not in it are the basic ones, the other keys are ignored

                return:
                    GraphicTheme (None if a value is not conform)
        """
        theme = None

        if GraphicThemeTool.check_attribute_type_conformity(values, dict) and GraphicThemeTool.check_theme_name_conformity(values.get("themeName")):
            themeValues = {name: values[name] for name in ("themeName", "themeColors", "themeFonts", "themeSizes", "themeOptions") if name in values}

            try:
                theme = GraphicTheme(**themeValues, readOnly=False)
            except Exception as error:
                theme = None

        return theme
