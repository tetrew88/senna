"""extra import"""
import json
from datetime import datetime

"""core imports"""
from classes.mainClass import *
from classes.tools.folderTools.folderTool import FolderTool

"""basic values"""
BASIC_DESCRIPTION = "instance of folder"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a folder of the disk"

class Folder(MainClass):
    """
        class contained all informations of a folder of the disk, searched with the FolderTool:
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

                folderPath: str
                includeContent: bool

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

                folder informations (snapshot of the folder at the last search):
                    includeContent: allow to know if all the subfolders are read for compute the size and the counts at the next search, False avoids a long search on a very big folder (bool)
                    folderPath: absolute path of the folder, the link itself if the folder is a link (str)
                    folderRealPath: real path of the folder, target of the link if the folder is a link (str) (readonly)
                    folderParentDirectory: path of the parent directory of the folder (str) (readonly)
                    folderName: name of the folder, "" for the root of a disk (str) (readonly)
                    folderPermissions: octal permissions of the folder, "" if the folder is not found (str) (readonly)
                    folderExists: allow to know if the folder was found on the disk (bool) (readonly)
                    folderIsReadable: allow to know if the content of the folder can be listed (bool) (readonly)
                    folderIsWritable: allow to know if the folder is writable (bool) (readonly)
                    folderIsTraversable: allow to know if the elements of the folder can be reached (bool) (readonly)
                    folderIsLink: allow to know if the folder is a symbolic link or a Windows junction (bool) (readonly)
                    folderIsEmpty: allow to know if the folder contains nothing, False if the folder is not found or not readable (bool) (readonly)
                    folderSize: size in bytes of all the files of the folder, at all the levels, -1 if the content is not analyzed (int) (readonly)
                    folderFileCount: number of files of the folder, at all the levels, -1 if the content is not analyzed (int) (readonly)
                    folderSubfolderCount: number of subfolders of the folder, at all the levels, -1 if the content is not analyzed (int) (readonly)
                    folderContentIsComplete: allow to know if all the content was analyzed, False if an element could not be read (the size and the counts are then a minimum) or if the content is not analyzed (bool) (readonly)
                    folderCreationDatetime: creation datetime of the folder (on Linux: last change of the metadata if the system does not give the creation), in UTC (datetime or None) (readonly)
                    folderCreationDatetimeIsoFormat (str) (readonly)
                    folderModificationDatetime: datetime of the last modification of the folder, in UTC (datetime or None) (readonly)
                    folderModificationDatetimeIsoFormat (str) (readonly)
                    folderAccessDatetime: datetime of the last access of the folder, in UTC (datetime or None) (readonly)
                    folderAccessDatetimeIsoFormat (str) (readonly)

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
                __init__: init of the class, search the informations of the folder on the disk

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, without search on the disk (return: Folder)
                    __init_from_json__: method used for initialize the class from json value, without search on the disk (return: Folder)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the disk (return: Folder)
                    search_folder_informations: method used for search all the informations of a folder on the disk (return: dict)

                check methods:
                    check_includeContent_conformity: method used for check the conformity of the includeContent attribute (return: bool)
                    check_folderPath_conformity: method used for check the conformity of the folderPath attribute (return: bool)
                    check_folderRealPath_conformity: method used for check the conformity of the folderRealPath attribute (return: bool)
                    check_folderParentDirectory_conformity: method used for check the conformity of the folderParentDirectory attribute (return: bool)
                    check_folderName_conformity: method used for check the conformity of the folderName attribute (return: bool)
                    check_folderPermissions_conformity: method used for check the conformity of the folderPermissions attribute (return: bool)
                    check_folderExists_conformity: method used for check the conformity of the folderExists attribute (return: bool)
                    check_folderIsReadable_conformity: method used for check the conformity of the folderIsReadable attribute (return: bool)
                    check_folderIsWritable_conformity: method used for check the conformity of the folderIsWritable attribute (return: bool)
                    check_folderIsTraversable_conformity: method used for check the conformity of the folderIsTraversable attribute (return: bool)
                    check_folderIsLink_conformity: method used for check the conformity of the folderIsLink attribute (return: bool)
                    check_folderIsEmpty_conformity: method used for check the conformity of the folderIsEmpty attribute (return: bool)
                    check_folderSize_conformity: method used for check the conformity of the folderSize attribute (return: bool)
                    check_folderFileCount_conformity: method used for check the conformity of the folderFileCount attribute (return: bool)
                    check_folderSubfolderCount_conformity: method used for check the conformity of the folderSubfolderCount attribute (return: bool)
                    check_folderContentIsComplete_conformity: method used for check the conformity of the folderContentIsComplete attribute (return: bool)
                    check_folderCreationDatetime_conformity: method used for check the conformity of the folderCreationDatetime attribute (return: bool)
                    check_folderModificationDatetime_conformity: method used for check the conformity of the folderModificationDatetime attribute (return: bool)
                    check_folderAccessDatetime_conformity: method used for check the conformity of the folderAccessDatetime attribute (return: bool)
                    check_folderCreationDatetimeIsoFormat_conformity: method used for check the conformity of the folderCreationDatetimeIsoFormat attribute (return: bool)
                    check_folderModificationDatetimeIsoFormat_conformity: method used for check the conformity of the folderModificationDatetimeIsoFormat attribute (return: bool)
                    check_folderAccessDatetimeIsoFormat_conformity: method used for check the conformity of the folderAccessDatetimeIsoFormat attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_folder_informations: method used for set the informations of the folder from a dict (return: bool)

                refresh methods:
                    refresh: method used for search again the informations of the folder on the disk (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, without search on the disk (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, folderPath: str = "", includeContent: bool = True, id: int = 0, readOnly: bool = True, classType: str = "Folder", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Folder", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(folderPath, str):
                if self.check_attribute_type_conformity(includeContent, bool):
                    self._includeContent = includeContent
                    self.restore_folder_informations(self.search_folder_informations(folderPath, includeContent))
                else:
                    raise TypeError("includeContent must be bool")
            else:
                raise TypeError("folderPath must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    Folder
        """
        self = False

        try:
            if Folder.check_attribute_type_conformity(data, dict):
                try:
                    self = Folder(
                        id=data["id"],
                        includeContent=data["includeContent"],
                        readOnly=data["readOnly"],
                        classType=data["classType"],
                        classId=data["classId"],
                        classCode=data["classCode"],
                        classLevel=data["classLevel"],
                        className=data["className"],
                        classDescription=data["classDescription"],
                        description=data["description"],
                        extraData=data["extraData"],
                        isActive=data["isActive"],
                        instanceVersion=data["instanceVersion"],
                        tags=data["tags"],
                        sourceName=data["sourceName"],
                        timeToLive=data["timeToLive"],
                        priority=data["priority"]
                    )
                    self.restore_folder_informations(data)
                    self.restore_identity(data)
                except Exception as error:
                    raise error
            else:
                raise TypeError("data must be dict")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_json__(data):
        """
            method used for init the class from a json value

                return:
                    Folder
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = Folder.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    Folder
        """
        self = dictData = False

        try:
            if Folder.check_attribute_type_conformity(data, bytes):
                self = Folder.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def search_folder_informations(folderPath: str, includeContent: bool = True):
        """
            method used for search all the informations of a folder on the disk with the FolderTool

                return:
                    dict
        """
        path = FolderTool.normalize_path(folderPath)
        metadata = FolderTool.get_folder_metadata(path, includeContent)

        return {
            'folderPath': path,
            'folderRealPath': FolderTool.get_folder_path(path),
            'folderParentDirectory': FolderTool.get_folder_parent_directory(path),
            'folderName': FolderTool.get_folder_name(path),
            'folderPermissions': metadata.get("permissions", ""),
            'folderExists': metadata != {},
            'folderIsReadable': metadata.get("isReadable", False),
            'folderIsWritable': metadata.get("isWritable", False),
            'folderIsTraversable': metadata.get("isTraversable", False),
            'folderIsLink': FolderTool.is_folder_link(path),
            'folderIsEmpty': metadata.get("isEmpty", False),
            'folderSize': metadata.get("size", -1),
            'folderFileCount': metadata.get("fileCount", -1),
            'folderSubfolderCount': metadata.get("subfolderCount", -1),
            'folderContentIsComplete': metadata.get("contentIsComplete", False),
            'folderCreationDatetimeIsoFormat': metadata.get("creationDatetimeIsoFormat", ""),
            'folderModificationDatetimeIsoFormat': metadata.get("modificationDatetimeIsoFormat", ""),
            'folderAccessDatetimeIsoFormat': metadata.get("accessDatetimeIsoFormat", "")
        }

    ###Properties###
    @property
    def includeContent(self):
        return self._includeContent

    @includeContent.setter
    def includeContent(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._includeContent = value
                self.update_update_informations()
            else:
                raise TypeError("includeContent must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def folderPath(self):
        return self._folderPath

    @folderPath.setter
    def folderPath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self.restore_folder_informations(self.search_folder_informations(value, self.includeContent))
                self.update_update_informations()
            else:
                raise TypeError("folderPath must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def folderRealPath(self):
        return self._folderRealPath

    @folderRealPath.setter
    def folderRealPath(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderParentDirectory(self):
        return self._folderParentDirectory

    @folderParentDirectory.setter
    def folderParentDirectory(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderName(self):
        return self._folderName

    @folderName.setter
    def folderName(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderPermissions(self):
        return self._folderPermissions

    @folderPermissions.setter
    def folderPermissions(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderExists(self):
        return self._folderExists

    @folderExists.setter
    def folderExists(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderIsReadable(self):
        return self._folderIsReadable

    @folderIsReadable.setter
    def folderIsReadable(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderIsWritable(self):
        return self._folderIsWritable

    @folderIsWritable.setter
    def folderIsWritable(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderIsTraversable(self):
        return self._folderIsTraversable

    @folderIsTraversable.setter
    def folderIsTraversable(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderIsLink(self):
        return self._folderIsLink

    @folderIsLink.setter
    def folderIsLink(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderIsEmpty(self):
        return self._folderIsEmpty

    @folderIsEmpty.setter
    def folderIsEmpty(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderSize(self):
        return self._folderSize

    @folderSize.setter
    def folderSize(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderFileCount(self):
        return self._folderFileCount

    @folderFileCount.setter
    def folderFileCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderSubfolderCount(self):
        return self._folderSubfolderCount

    @folderSubfolderCount.setter
    def folderSubfolderCount(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderContentIsComplete(self):
        return self._folderContentIsComplete

    @folderContentIsComplete.setter
    def folderContentIsComplete(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderCreationDatetime(self):
        return self._folderCreationDatetime

    @folderCreationDatetime.setter
    def folderCreationDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderModificationDatetime(self):
        return self._folderModificationDatetime

    @folderModificationDatetime.setter
    def folderModificationDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderAccessDatetime(self):
        return self._folderAccessDatetime

    @folderAccessDatetime.setter
    def folderAccessDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderCreationDatetimeIsoFormat(self):
        isoFormat = ""

        if self.folderCreationDatetime is not None:
            isoFormat = self.folderCreationDatetime.isoformat()

        return isoFormat

    @folderCreationDatetimeIsoFormat.setter
    def folderCreationDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderModificationDatetimeIsoFormat(self):
        isoFormat = ""

        if self.folderModificationDatetime is not None:
            isoFormat = self.folderModificationDatetime.isoformat()

        return isoFormat

    @folderModificationDatetimeIsoFormat.setter
    def folderModificationDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def folderAccessDatetimeIsoFormat(self):
        isoFormat = ""

        if self.folderAccessDatetime is not None:
            isoFormat = self.folderAccessDatetime.isoformat()

        return isoFormat

    @folderAccessDatetimeIsoFormat.setter
    def folderAccessDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_includeContent_conformity(self):
        """
            method used for check the includeContent attribute conformity

                return:
                    bool
        """
        includeContentIsConform = False

        if self.check_attribute_type_conformity(self.includeContent, bool):
            includeContentIsConform = True

        return includeContentIsConform

    def check_folderPath_conformity(self):
        """
            method used for check the folderPath attribute conformity

                return:
                    bool
        """
        folderPathIsConform = False

        if self.check_attribute_type_conformity(self.folderPath, str):
            folderPathIsConform = True

        return folderPathIsConform

    def check_folderRealPath_conformity(self):
        """
            method used for check the folderRealPath attribute conformity

                return:
                    bool
        """
        folderRealPathIsConform = False

        if self.check_attribute_type_conformity(self.folderRealPath, str):
            folderRealPathIsConform = True

        return folderRealPathIsConform

    def check_folderParentDirectory_conformity(self):
        """
            method used for check the folderParentDirectory attribute conformity

                return:
                    bool
        """
        folderParentDirectoryIsConform = False

        if self.check_attribute_type_conformity(self.folderParentDirectory, str):
            folderParentDirectoryIsConform = True

        return folderParentDirectoryIsConform

    def check_folderName_conformity(self):
        """
            method used for check the folderName attribute conformity

                return:
                    bool
        """
        folderNameIsConform = False

        if self.check_attribute_type_conformity(self.folderName, str):
            folderNameIsConform = True

        return folderNameIsConform

    def check_folderPermissions_conformity(self):
        """
            method used for check the folderPermissions attribute conformity

                return:
                    bool
        """
        folderPermissionsIsConform = False

        if self.check_attribute_type_conformity(self.folderPermissions, str):
            folderPermissionsIsConform = True

        return folderPermissionsIsConform

    def check_folderExists_conformity(self):
        """
            method used for check the folderExists attribute conformity

                return:
                    bool
        """
        folderExistsIsConform = False

        if self.check_attribute_type_conformity(self.folderExists, bool):
            folderExistsIsConform = True

        return folderExistsIsConform

    def check_folderIsReadable_conformity(self):
        """
            method used for check the folderIsReadable attribute conformity

                return:
                    bool
        """
        folderIsReadableIsConform = False

        if self.check_attribute_type_conformity(self.folderIsReadable, bool):
            folderIsReadableIsConform = True

        return folderIsReadableIsConform

    def check_folderIsWritable_conformity(self):
        """
            method used for check the folderIsWritable attribute conformity

                return:
                    bool
        """
        folderIsWritableIsConform = False

        if self.check_attribute_type_conformity(self.folderIsWritable, bool):
            folderIsWritableIsConform = True

        return folderIsWritableIsConform

    def check_folderIsTraversable_conformity(self):
        """
            method used for check the folderIsTraversable attribute conformity

                return:
                    bool
        """
        folderIsTraversableIsConform = False

        if self.check_attribute_type_conformity(self.folderIsTraversable, bool):
            folderIsTraversableIsConform = True

        return folderIsTraversableIsConform

    def check_folderIsLink_conformity(self):
        """
            method used for check the folderIsLink attribute conformity

                return:
                    bool
        """
        folderIsLinkIsConform = False

        if self.check_attribute_type_conformity(self.folderIsLink, bool):
            folderIsLinkIsConform = True

        return folderIsLinkIsConform

    def check_folderIsEmpty_conformity(self):
        """
            method used for check the folderIsEmpty attribute conformity

                return:
                    bool
        """
        folderIsEmptyIsConform = False

        if self.check_attribute_type_conformity(self.folderIsEmpty, bool):
            folderIsEmptyIsConform = True

        return folderIsEmptyIsConform

    def check_folderSize_conformity(self):
        """
            method used for check the folderSize attribute conformity

                return:
                    bool
        """
        folderSizeIsConform = False

        if self.check_attribute_type_conformity(self.folderSize, int):
            folderSizeIsConform = True

        return folderSizeIsConform

    def check_folderFileCount_conformity(self):
        """
            method used for check the folderFileCount attribute conformity

                return:
                    bool
        """
        folderFileCountIsConform = False

        if self.check_attribute_type_conformity(self.folderFileCount, int):
            folderFileCountIsConform = True

        return folderFileCountIsConform

    def check_folderSubfolderCount_conformity(self):
        """
            method used for check the folderSubfolderCount attribute conformity

                return:
                    bool
        """
        folderSubfolderCountIsConform = False

        if self.check_attribute_type_conformity(self.folderSubfolderCount, int):
            folderSubfolderCountIsConform = True

        return folderSubfolderCountIsConform

    def check_folderContentIsComplete_conformity(self):
        """
            method used for check the folderContentIsComplete attribute conformity

                return:
                    bool
        """
        folderContentIsCompleteIsConform = False

        if self.check_attribute_type_conformity(self.folderContentIsComplete, bool):
            folderContentIsCompleteIsConform = True

        return folderContentIsCompleteIsConform

    def check_folderCreationDatetime_conformity(self):
        """
            method used for check the folderCreationDatetime attribute conformity

                return:
                    bool
        """
        folderCreationDatetimeIsConform = False

        if self.folderCreationDatetime is None or self.check_attribute_type_conformity(self.folderCreationDatetime, datetime):
            folderCreationDatetimeIsConform = True

        return folderCreationDatetimeIsConform

    def check_folderModificationDatetime_conformity(self):
        """
            method used for check the folderModificationDatetime attribute conformity

                return:
                    bool
        """
        folderModificationDatetimeIsConform = False

        if self.folderModificationDatetime is None or self.check_attribute_type_conformity(self.folderModificationDatetime, datetime):
            folderModificationDatetimeIsConform = True

        return folderModificationDatetimeIsConform

    def check_folderAccessDatetime_conformity(self):
        """
            method used for check the folderAccessDatetime attribute conformity

                return:
                    bool
        """
        folderAccessDatetimeIsConform = False

        if self.folderAccessDatetime is None or self.check_attribute_type_conformity(self.folderAccessDatetime, datetime):
            folderAccessDatetimeIsConform = True

        return folderAccessDatetimeIsConform

    def check_folderCreationDatetimeIsoFormat_conformity(self):
        """
            method used for check the folderCreationDatetimeIsoFormat attribute conformity

                return:
                    bool
        """
        folderCreationDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.folderCreationDatetimeIsoFormat, str):
            folderCreationDatetimeIsoFormatIsConform = True

        return folderCreationDatetimeIsoFormatIsConform

    def check_folderModificationDatetimeIsoFormat_conformity(self):
        """
            method used for check the folderModificationDatetimeIsoFormat attribute conformity

                return:
                    bool
        """
        folderModificationDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.folderModificationDatetimeIsoFormat, str):
            folderModificationDatetimeIsoFormatIsConform = True

        return folderModificationDatetimeIsoFormatIsConform

    def check_folderAccessDatetimeIsoFormat_conformity(self):
        """
            method used for check the folderAccessDatetimeIsoFormat attribute conformity

                return:
                    bool
        """
        folderAccessDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.folderAccessDatetimeIsoFormat, str):
            folderAccessDatetimeIsoFormatIsConform = True

        return folderAccessDatetimeIsoFormatIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_includeContent_conformity() and self.check_folderPath_conformity()
                    and self.check_folderRealPath_conformity() and self.check_folderParentDirectory_conformity()
                    and self.check_folderName_conformity() and self.check_folderPermissions_conformity()
                    and self.check_folderExists_conformity() and self.check_folderIsReadable_conformity()
                    and self.check_folderIsWritable_conformity() and self.check_folderIsTraversable_conformity()
                    and self.check_folderIsLink_conformity() and self.check_folderIsEmpty_conformity()
                    and self.check_folderSize_conformity() and self.check_folderFileCount_conformity()
                    and self.check_folderSubfolderCount_conformity() and self.check_folderContentIsComplete_conformity()
                    and self.check_folderCreationDatetime_conformity() and self.check_folderModificationDatetime_conformity()
                    and self.check_folderAccessDatetime_conformity() and self.check_folderCreationDatetimeIsoFormat_conformity()
                    and self.check_folderModificationDatetimeIsoFormat_conformity() and self.check_folderAccessDatetimeIsoFormat_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_folder_informations(self, data: dict):
        """
            method used for set the informations of the folder from a dict, without search on the disk

                return:
                    bool
        """
        folderDatetimes = {}

        for key in ["folderPath", "folderRealPath", "folderParentDirectory", "folderName", "folderPermissions"]:
            if self.check_attribute_type_conformity(data[key], str) == False:
                raise TypeError(f"{key} must be str")

        for key in ["folderExists", "folderIsReadable", "folderIsWritable", "folderIsTraversable", "folderIsLink", "folderIsEmpty", "folderContentIsComplete"]:
            if self.check_attribute_type_conformity(data[key], bool) == False:
                raise TypeError(f"{key} must be bool")

        for key in ["folderSize", "folderFileCount", "folderSubfolderCount"]:
            if self.check_attribute_type_conformity(data[key], int) == False:
                raise TypeError(f"{key} must be int")

        for key in ["folderCreationDatetimeIsoFormat", "folderModificationDatetimeIsoFormat", "folderAccessDatetimeIsoFormat"]:
            if self.check_attribute_type_conformity(data[key], str) == False:
                raise TypeError(f"{key} must be str")

            folderDatetimes[key] = self.get_utc_datetime_from_iso_format(data[key]) if data[key] != "" else None

        self._folderPath = data["folderPath"]
        self._folderRealPath = data["folderRealPath"]
        self._folderParentDirectory = data["folderParentDirectory"]
        self._folderName = data["folderName"]
        self._folderPermissions = data["folderPermissions"]
        self._folderExists = data["folderExists"]
        self._folderIsReadable = data["folderIsReadable"]
        self._folderIsWritable = data["folderIsWritable"]
        self._folderIsTraversable = data["folderIsTraversable"]
        self._folderIsLink = data["folderIsLink"]
        self._folderIsEmpty = data["folderIsEmpty"]
        self._folderSize = data["folderSize"]
        self._folderFileCount = data["folderFileCount"]
        self._folderSubfolderCount = data["folderSubfolderCount"]
        self._folderContentIsComplete = data["folderContentIsComplete"]
        self._folderCreationDatetime = folderDatetimes["folderCreationDatetimeIsoFormat"]
        self._folderModificationDatetime = folderDatetimes["folderModificationDatetimeIsoFormat"]
        self._folderAccessDatetime = folderDatetimes["folderAccessDatetimeIsoFormat"]

        return True

    """refresh methods"""
    def refresh(self):
        """
            method used for search again the informations of the folder on the disk

                return:
                    bool (True if the search was done, folderExists allow to know if the folder was found)
        """
        success = False

        if self.readOnly == False and self.folderPath != "":
            self.folderPath = self.folderPath
            success = True

        return success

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
                # includeContent before folderPath: the search uses it
                if "includeContent" in updateData.keys():
                    self.includeContent = updateData["includeContent"]
                    success = True

                if "folderPath" in updateData.keys():
                    self.folderPath = updateData["folderPath"]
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
                data = {
                    'includeContent': self.includeContent,
                    'folderPath': self.folderPath,
                    'folderRealPath': self.folderRealPath,
                    'folderParentDirectory': self.folderParentDirectory,
                    'folderName': self.folderName,
                    'folderPermissions': self.folderPermissions,
                    'folderExists': self.folderExists,
                    'folderIsReadable': self.folderIsReadable,
                    'folderIsWritable': self.folderIsWritable,
                    'folderIsTraversable': self.folderIsTraversable,
                    'folderIsLink': self.folderIsLink,
                    'folderIsEmpty': self.folderIsEmpty,
                    'folderSize': self.folderSize,
                    'folderFileCount': self.folderFileCount,
                    'folderSubfolderCount': self.folderSubfolderCount,
                    'folderContentIsComplete': self.folderContentIsComplete,
                    'folderCreationDatetimeIsoFormat': self.folderCreationDatetimeIsoFormat,
                    'folderModificationDatetimeIsoFormat': self.folderModificationDatetimeIsoFormat,
                    'folderAccessDatetimeIsoFormat': self.folderAccessDatetimeIsoFormat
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
                    self.includeContent = data['includeContent']
                    self.restore_folder_informations(data)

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
                includeContent: {self.includeContent}\n\
                folderPath: {self.folderPath}\n\
                folderRealPath: {self.folderRealPath}\n\
                folderParentDirectory: {self.folderParentDirectory}\n\
                folderName: {self.folderName}\n\
                folderPermissions: {self.folderPermissions}\n\
                folderExists: {self.folderExists}\n\
                folderIsReadable: {self.folderIsReadable}\n\
                folderIsWritable: {self.folderIsWritable}\n\
                folderIsTraversable: {self.folderIsTraversable}\n\
                folderIsLink: {self.folderIsLink}\n\
                folderIsEmpty: {self.folderIsEmpty}\n\
                folderSize: {self.folderSize}\n\
                folderFileCount: {self.folderFileCount}\n\
                folderSubfolderCount: {self.folderSubfolderCount}\n\
                folderContentIsComplete: {self.folderContentIsComplete}\n\
                folderCreationDatetimeIsoFormat: {self.folderCreationDatetimeIsoFormat}\n\
                folderModificationDatetimeIsoFormat: {self.folderModificationDatetimeIsoFormat}\n\
                folderAccessDatetimeIsoFormat: {self.folderAccessDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT