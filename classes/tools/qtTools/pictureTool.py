"""extra import"""
import os

"""graphic import"""
# a computer without screen can use senna without Qt: no picture is then read
try:
    from PySide6.QtCore import QSize, Qt
    from PySide6.QtGui import QImage, QImageIOHandler, QImageReader, QPixmap
    PICTURE_READER_IS_INSTALLED = True
except ImportError:
    PICTURE_READER_IS_INSTALLED = False

"""core imports"""
from globalValues import MAX_PICTURE_SIDE
from globalValues import MAX_PICTURES
from globalValues import PICTURE_EXTENSIONS
from classes.tools.qtTools.qtTool import QtTool
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of picture tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a picture tool"

class PictureTool(Tool):
    """
        class contained all basic information/functinality of a picture tool:

            (it searches and reads the photos and the wallpapers: for draw them, see draw_picture of the QtTool)

            a large photo takes time: read_picture can be used in a thread, then create_screen_picture must be called by the thread of the window

            example:
                names = PictureTool.find_pictures("/home/senna/photos")                          # ["cat.jpg", "holidays.png"]
                image = PictureTool.read_picture("/home/senna/photos/cat.jpg", 1280, 800)        # its borders are cut, it fills the screen
                picture = PictureTool.create_screen_picture(image)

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

                picture tool informations:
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
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: PictureTool)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: PictureTool)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: PictureTool)
                    check_picture_name_conformity: method used for check the name of a picture: it has the extension of a picture, it is not hidden, and it is not in another folder (return: bool)

                search methods:
                    find_pictures: method used for get the names of the pictures of a folder, in alphabetical order (the folders in it are not read) (return: list(str) ([] if the folder can not be read))
                    get_picture_path: method used for get the path of a picture chosen by a user: it can not leave the folder (return: str ("" if the name is not conform))

                read methods:
                    read_picture: method used for read a picture which fills an area: it keeps its proportions, its borders are cut if needed (return: QImage (None if it is not a picture, or if Qt is not installed))
                    create_screen_picture: method used for prepare a picture read by read_picture for draw it quickly, in the thread of the window (return: QPixmap (None if it is not a picture, or if it is not the thread of the window))
                    get_average_color: method used for get the average color of a picture, for example for know if a text written on it must be dark or white (return: str (#rrggbb, "" if it is not a picture))


    """

    def __init__(self, toolId: int = 1, toolType: str = "pictureTool", toolName: str = "PictureTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "PictureTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "PictureTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
    """check methods"""
    @staticmethod
    def check_picture_name_conformity(name: str):
        """
            method used for check the name of a picture: it has the extension of a picture, it is not hidden, and it is not in another folder

                return:
                    bool
        """
        nameIsConform = False

        if PictureTool.check_attribute_type_conformity(name, str):
            extension = os.path.splitext(name)[1].lower()
            # the separator of Windows is also refused on the other systems: the name can come from another computer
            nameIsConform = extension in PICTURE_EXTENSIONS and name.startswith(".") == False and "/" not in name and "\\" not in name and name.isprintable()

        return nameIsConform

    """search methods"""
    @staticmethod
    def find_pictures(folderPath: str, maximum: int = MAX_PICTURES):
        """
            method used for get the names of the pictures of a folder, in alphabetical order (the folders in it are not read)

                return:
                    list(str) ([] if the folder can not be read)
        """
        names = []

        if PictureTool.check_attribute_type_conformity(folderPath, str) and PictureTool.check_attribute_type_conformity(maximum, int):
            try:
                for name in sorted(os.listdir(folderPath), key=str.lower):
                    if len(names) < maximum and PictureTool.check_picture_name_conformity(name) and os.path.isfile(os.path.join(folderPath, name)):
                        names.append(name)
            except (OSError, ValueError):
                names = []

        return names

    @staticmethod
    def get_picture_path(folderPath: str, name: str):
        """
            method used for get the path of a picture chosen by a user: it can not leave the folder

                return:
                    str ("" if the name is not conform)
        """
        path = ""

        if PictureTool.check_attribute_type_conformity(folderPath, str) and PictureTool.check_picture_name_conformity(name):
            path = os.path.join(folderPath, name)

        return path

    """read methods"""
    @staticmethod
    def read_picture(filePath: str, width: int, height: int):
        """
            method used for read a picture which fills an area: it keeps its proportions, its borders are cut if needed
            (it can be used in a thread. A large photo is directly read in its small size: much faster)

                return:
                    QImage (None if it is not a picture, or if Qt is not installed)
        """
        picture = None
        sizeIsConform = all(PictureTool.check_attribute_type_conformity(side, int) and 0 < side <= MAX_PICTURE_SIDE for side in (width, height))

        if PICTURE_READER_IS_INSTALLED and sizeIsConform and PictureTool.check_attribute_type_conformity(filePath, str):
            reader = QImageReader(filePath)
            # a phone writes in the photo how it was held
            reader.setAutoTransform(True)
            size = reader.size()

            if size.isValid() and size.width() > 0 and size.height() > 0:
                wantedSize = QSize(width, height)

                if bool(reader.transformation() & QImageIOHandler.Transformation.TransformationRotate90):
                    wantedSize = QSize(height, width)

                if size.width() > wantedSize.width() and size.height() > wantedSize.height():
                    reader.setScaledSize(size.scaled(wantedSize, Qt.AspectRatioMode.KeepAspectRatioByExpanding))

                image = reader.read()

                if image.isNull() == False:
                    image = image.scaled(width, height, Qt.AspectRatioMode.KeepAspectRatioByExpanding, Qt.TransformationMode.SmoothTransformation)
                    image = image.copy((image.width() - width) // 2, (image.height() - height) // 2, width, height)
                    picture = image.convertToFormat(QImage.Format.Format_RGB32)

        return picture

    @staticmethod
    def create_screen_picture(image, pixelRatio=1):
        """
            method used for prepare a picture read by read_picture for draw it quickly, in the thread of the window
            (pixelRatio: number of real pixels for a pixel of the window, see get_pixel_ratio of the QtTool)

                return:
                    QPixmap (None if it is not a picture, or if it is not the thread of the window)
        """
        picture = None

        if PICTURE_READER_IS_INSTALLED and isinstance(image, QImage) and image.isNull() == False and QtTool.is_window_thread():
            if QtTool.check_number_conformity(pixelRatio) and pixelRatio > 0:
                picture = QPixmap.fromImage(image)
                picture.setDevicePixelRatio(pixelRatio)

        return picture

    @staticmethod
    def get_average_color(image):
        """
            method used for get the average color of a picture, for example for know if a text written on it must be dark or white

                return:
                    str (#rrggbb, "" if it is not a picture)
        """
        color = ""

        if PICTURE_READER_IS_INSTALLED and isinstance(image, QImage) and image.isNull() == False:
            # Qt does the average: the whole picture becomes one pixel
            color = image.scaled(1, 1, Qt.AspectRatioMode.IgnoreAspectRatio, Qt.TransformationMode.SmoothTransformation).pixelColor(0, 0).name()

        return color
