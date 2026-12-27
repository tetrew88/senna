"""extra import"""
import json
from datetime import datetime
from pathlib import Path

"""core imports"""
from classes.mainClass import *
from classes.tools.fileTools.fileTool import FileTool

"""basic values"""
BASIC_DESCRIPTION = "instance of file"
BASIC_CLASS_DESCRIPTION = "class contained all informations of a file of the disk"

class File(MainClass):
    """
        class contained all informations of a file of the disk, searched with the FileTool:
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

                filePath: str
                includeChecksum: bool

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

                file informations (snapshot of the file at the last search):
                    includeChecksum: allow to know if the content of the file is read for compute fileChecksum at the next search (bool)
                    filePath: absolute path of the file, the link itself if the file is a symbolic link (str)
                    fileRealPath: real path of the file, target of the link if the file is a symbolic link (str) (readonly)
                    fileDirectory: path of the parent directory of the file (str) (readonly)
                    fileName: name of the file with the extension (str) (readonly)
                    fileBaseName: name of the file without the extension (str) (readonly)
                    fileExtension: extension of the file (str) (readonly)
                    fileSize: size of the file in bytes, -1 if the file is not found (int) (readonly)
                    filePermissions: octal permissions of the file, "" if the file is not found (str) (readonly)
                    fileChecksum: SHA-256 checksum of the content of the file, "" if not computed (str) (readonly)
                    fileExists: allow to know if the file was found on the disk (bool) (readonly)
                    fileIsReadable: allow to know if the file is readable (bool) (readonly)
                    fileIsWritable: allow to know if the file is writable (bool) (readonly)
                    fileIsExecutable: allow to know if the file is executable (bool) (readonly)
                    fileIsSymlink: allow to know if the file is a symbolic link (bool) (readonly)
                    fileCreationDatetime: creation datetime of the file (on Linux: last change of the metadata if the system does not give the creation), in UTC (datetime or None) (readonly)
                    fileCreationDatetimeIsoFormat (str) (readonly)
                    fileModificationDatetime: datetime of the last modification of the file, in UTC (datetime or None) (readonly)
                    fileModificationDatetimeIsoFormat (str) (readonly)
                    fileAccessDatetime: datetime of the last access of the file, in UTC (datetime or None) (readonly)
                    fileAccessDatetimeIsoFormat (str) (readonly)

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
                __init__: init of the class, search the informations of the file on the disk

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, without search on the disk (return: File)
                    __init_from_json__: method used for initialize the class from json value, without search on the disk (return: File)
                    __init_from_bytes__: method used for initialize the class from bytes value, without search on the disk (return: File)
                    normalize_path: method used for get the absolute path of a file without follow the link (return: str)
                    search_file_informations: method used for search all the informations of a file on the disk (return: dict)

                check methods:
                    check_includeChecksum_conformity: method used for check the conformity of the includeChecksum attribute (return: bool)
                    check_filePath_conformity: method used for check the conformity of the filePath attribute (return: bool)
                    check_fileRealPath_conformity: method used for check the conformity of the fileRealPath attribute (return: bool)
                    check_fileDirectory_conformity: method used for check the conformity of the fileDirectory attribute (return: bool)
                    check_fileName_conformity: method used for check the conformity of the fileName attribute (return: bool)
                    check_fileBaseName_conformity: method used for check the conformity of the fileBaseName attribute (return: bool)
                    check_fileExtension_conformity: method used for check the conformity of the fileExtension attribute (return: bool)
                    check_fileSize_conformity: method used for check the conformity of the fileSize attribute (return: bool)
                    check_filePermissions_conformity: method used for check the conformity of the filePermissions attribute (return: bool)
                    check_fileChecksum_conformity: method used for check the conformity of the fileChecksum attribute (return: bool)
                    check_fileExists_conformity: method used for check the conformity of the fileExists attribute (return: bool)
                    check_fileIsReadable_conformity: method used for check the conformity of the fileIsReadable attribute (return: bool)
                    check_fileIsWritable_conformity: method used for check the conformity of the fileIsWritable attribute (return: bool)
                    check_fileIsExecutable_conformity: method used for check the conformity of the fileIsExecutable attribute (return: bool)
                    check_fileIsSymlink_conformity: method used for check the conformity of the fileIsSymlink attribute (return: bool)
                    check_fileCreationDatetime_conformity: method used for check the conformity of the fileCreationDatetime attribute (return: bool)
                    check_fileModificationDatetime_conformity: method used for check the conformity of the fileModificationDatetime attribute (return: bool)
                    check_fileAccessDatetime_conformity: method used for check the conformity of the fileAccessDatetime attribute (return: bool)
                    check_fileCreationDatetimeIsoFormat_conformity: method used for check the conformity of the fileCreationDatetimeIsoFormat attribute (return: bool)
                    check_fileModificationDatetimeIsoFormat_conformity: method used for check the conformity of the fileModificationDatetimeIsoFormat attribute (return: bool)
                    check_fileAccessDatetimeIsoFormat_conformity: method used for check the conformity of the fileAccessDatetimeIsoFormat attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                restore methods:
                    restore_file_informations: method used for set the informations of the file from a dict (return: bool)

                refresh methods:
                    refresh: method used for search again the informations of the file on the disk (return: bool)

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, without search on the disk (return: bool)

                base methods:
                    __str__: text of the class (return: str (NOT_CONFORM_TEXT if the class is not conform))
    """

    def __init__(self, filePath: str = "", includeChecksum: bool = True, id: int = 0, readOnly: bool = True, classType: str = "File", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "File", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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

            if self.check_attribute_type_conformity(filePath, str):
                if self.check_attribute_type_conformity(includeChecksum, bool):
                    self._includeChecksum = includeChecksum
                    self.restore_file_informations(self.search_file_informations(filePath, includeChecksum))
                else:
                    raise TypeError("includeChecksum must be bool")
            else:
                raise TypeError("filePath must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    File
        """
        self = False

        try:
            if File.check_attribute_type_conformity(data, dict):
                try:
                    self = File(
                        id=data["id"],
                        includeChecksum=data["includeChecksum"],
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
                    self.restore_file_informations(data)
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
                    File
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = File.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    File
        """
        self = dictData = False

        try:
            if File.check_attribute_type_conformity(data, bytes):
                self = File.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    @staticmethod
    def normalize_path(filePath: str):
        """
            method used for get the absolute path of a file without follow the link
            (FileTool.get_file_path give the path of the target of the link)

                return:
                    str
        """
        normalizedPath = ""

        if File.check_attribute_type_conformity(filePath, str) and filePath.strip() != "":
            path = Path(filePath)

            # only "~" alone is the user directory: "~$report.docx" is a valid file name
            if path.parts[:1] == ("~",):
                path = path.expanduser()

            path = path.absolute()

            if path.name in ("", ".."):
                normalizedPath = FileTool.get_file_path(str(path))
            else:
                normalizedPath = str(Path(FileTool.get_file_path(str(path.parent))) / path.name)

        return normalizedPath

    @staticmethod
    def search_file_informations(filePath: str, includeChecksum: bool = True):
        """
            method used for search all the informations of a file on the disk with the FileTool

                return:
                    dict
        """
        path = File.normalize_path(filePath)
        metadata = FileTool.get_file_metadata(path, includeChecksum)

        return {
            'filePath': path,
            'fileRealPath': FileTool.get_file_path(path),
            'fileDirectory': str(Path(path).parent) if path != "" else "",
            'fileName': FileTool.get_file_name(path),
            'fileBaseName': FileTool.get_file_name(path, withExtension=False),
            'fileExtension': FileTool.get_file_extension(path),
            'fileSize': metadata.get("size", -1),
            'filePermissions': metadata.get("permissions", ""),
            'fileChecksum': metadata.get("checksum", ""),
            'fileExists': metadata != {},
            'fileIsReadable': metadata.get("isReadable", False),
            'fileIsWritable': metadata.get("isWritable", False),
            'fileIsExecutable': metadata.get("isExecutable", False),
            'fileIsSymlink': FileTool.is_file_symlink(path),
            'fileCreationDatetimeIsoFormat': metadata.get("creationDatetimeIsoFormat", ""),
            'fileModificationDatetimeIsoFormat': metadata.get("modificationDatetimeIsoFormat", ""),
            'fileAccessDatetimeIsoFormat': metadata.get("accessDatetimeIsoFormat", "")
        }

    ###Properties###
    @property
    def includeChecksum(self):
        return self._includeChecksum

    @includeChecksum.setter
    def includeChecksum(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, bool):
                self._includeChecksum = value
                self.update_update_informations()
            else:
                raise TypeError("includeChecksum must be bool")
        else:
            raise PermissionError("readOnly class")

    @property
    def filePath(self):
        return self._filePath

    @filePath.setter
    def filePath(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self.restore_file_informations(self.search_file_informations(value, self.includeChecksum))
                self.update_update_informations()
            else:
                raise TypeError("filePath must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def fileRealPath(self):
        return self._fileRealPath

    @fileRealPath.setter
    def fileRealPath(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileDirectory(self):
        return self._fileDirectory

    @fileDirectory.setter
    def fileDirectory(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileName(self):
        return self._fileName

    @fileName.setter
    def fileName(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileBaseName(self):
        return self._fileBaseName

    @fileBaseName.setter
    def fileBaseName(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileExtension(self):
        return self._fileExtension

    @fileExtension.setter
    def fileExtension(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileSize(self):
        return self._fileSize

    @fileSize.setter
    def fileSize(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def filePermissions(self):
        return self._filePermissions

    @filePermissions.setter
    def filePermissions(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileChecksum(self):
        return self._fileChecksum

    @fileChecksum.setter
    def fileChecksum(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileExists(self):
        return self._fileExists

    @fileExists.setter
    def fileExists(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileIsReadable(self):
        return self._fileIsReadable

    @fileIsReadable.setter
    def fileIsReadable(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileIsWritable(self):
        return self._fileIsWritable

    @fileIsWritable.setter
    def fileIsWritable(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileIsExecutable(self):
        return self._fileIsExecutable

    @fileIsExecutable.setter
    def fileIsExecutable(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileIsSymlink(self):
        return self._fileIsSymlink

    @fileIsSymlink.setter
    def fileIsSymlink(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileCreationDatetime(self):
        return self._fileCreationDatetime

    @fileCreationDatetime.setter
    def fileCreationDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileModificationDatetime(self):
        return self._fileModificationDatetime

    @fileModificationDatetime.setter
    def fileModificationDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileAccessDatetime(self):
        return self._fileAccessDatetime

    @fileAccessDatetime.setter
    def fileAccessDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileCreationDatetimeIsoFormat(self):
        isoFormat = ""

        if self.fileCreationDatetime is not None:
            isoFormat = self.fileCreationDatetime.isoformat()

        return isoFormat

    @fileCreationDatetimeIsoFormat.setter
    def fileCreationDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileModificationDatetimeIsoFormat(self):
        isoFormat = ""

        if self.fileModificationDatetime is not None:
            isoFormat = self.fileModificationDatetime.isoformat()

        return isoFormat

    @fileModificationDatetimeIsoFormat.setter
    def fileModificationDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def fileAccessDatetimeIsoFormat(self):
        isoFormat = ""

        if self.fileAccessDatetime is not None:
            isoFormat = self.fileAccessDatetime.isoformat()

        return isoFormat

    @fileAccessDatetimeIsoFormat.setter
    def fileAccessDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_includeChecksum_conformity(self):
        """
            method used for check the includeChecksum attribute conformity

                return:
                    bool
        """
        includeChecksumIsConform = False

        if self.check_attribute_type_conformity(self.includeChecksum, bool):
            includeChecksumIsConform = True

        return includeChecksumIsConform

    def check_filePath_conformity(self):
        """
            method used for check the filePath attribute conformity

                return:
                    bool
        """
        filePathIsConform = False

        if self.check_attribute_type_conformity(self.filePath, str):
            filePathIsConform = True

        return filePathIsConform

    def check_fileRealPath_conformity(self):
        """
            method used for check the fileRealPath attribute conformity

                return:
                    bool
        """
        fileRealPathIsConform = False

        if self.check_attribute_type_conformity(self.fileRealPath, str):
            fileRealPathIsConform = True

        return fileRealPathIsConform

    def check_fileDirectory_conformity(self):
        """
            method used for check the fileDirectory attribute conformity

                return:
                    bool
        """
        fileDirectoryIsConform = False

        if self.check_attribute_type_conformity(self.fileDirectory, str):
            fileDirectoryIsConform = True

        return fileDirectoryIsConform

    def check_fileName_conformity(self):
        """
            method used for check the fileName attribute conformity

                return:
                    bool
        """
        fileNameIsConform = False

        if self.check_attribute_type_conformity(self.fileName, str):
            fileNameIsConform = True

        return fileNameIsConform

    def check_fileBaseName_conformity(self):
        """
            method used for check the fileBaseName attribute conformity

                return:
                    bool
        """
        fileBaseNameIsConform = False

        if self.check_attribute_type_conformity(self.fileBaseName, str):
            fileBaseNameIsConform = True

        return fileBaseNameIsConform

    def check_fileExtension_conformity(self):
        """
            method used for check the fileExtension attribute conformity

                return:
                    bool
        """
        fileExtensionIsConform = False

        if self.check_attribute_type_conformity(self.fileExtension, str):
            fileExtensionIsConform = True

        return fileExtensionIsConform

    def check_fileSize_conformity(self):
        """
            method used for check the fileSize attribute conformity

                return:
                    bool
        """
        fileSizeIsConform = False

        if self.check_attribute_type_conformity(self.fileSize, int):
            fileSizeIsConform = True

        return fileSizeIsConform

    def check_filePermissions_conformity(self):
        """
            method used for check the filePermissions attribute conformity

                return:
                    bool
        """
        filePermissionsIsConform = False

        if self.check_attribute_type_conformity(self.filePermissions, str):
            filePermissionsIsConform = True

        return filePermissionsIsConform

    def check_fileChecksum_conformity(self):
        """
            method used for check the fileChecksum attribute conformity

                return:
                    bool
        """
        fileChecksumIsConform = False

        if self.check_attribute_type_conformity(self.fileChecksum, str):
            fileChecksumIsConform = True

        return fileChecksumIsConform

    def check_fileExists_conformity(self):
        """
            method used for check the fileExists attribute conformity

                return:
                    bool
        """
        fileExistsIsConform = False

        if self.check_attribute_type_conformity(self.fileExists, bool):
            fileExistsIsConform = True

        return fileExistsIsConform

    def check_fileIsReadable_conformity(self):
        """
            method used for check the fileIsReadable attribute conformity

                return:
                    bool
        """
        fileIsReadableIsConform = False

        if self.check_attribute_type_conformity(self.fileIsReadable, bool):
            fileIsReadableIsConform = True

        return fileIsReadableIsConform

    def check_fileIsWritable_conformity(self):
        """
            method used for check the fileIsWritable attribute conformity

                return:
                    bool
        """
        fileIsWritableIsConform = False

        if self.check_attribute_type_conformity(self.fileIsWritable, bool):
            fileIsWritableIsConform = True

        return fileIsWritableIsConform

    def check_fileIsExecutable_conformity(self):
        """
            method used for check the fileIsExecutable attribute conformity

                return:
                    bool
        """
        fileIsExecutableIsConform = False

        if self.check_attribute_type_conformity(self.fileIsExecutable, bool):
            fileIsExecutableIsConform = True

        return fileIsExecutableIsConform

    def check_fileIsSymlink_conformity(self):
        """
            method used for check the fileIsSymlink attribute conformity

                return:
                    bool
        """
        fileIsSymlinkIsConform = False

        if self.check_attribute_type_conformity(self.fileIsSymlink, bool):
            fileIsSymlinkIsConform = True

        return fileIsSymlinkIsConform

    def check_fileCreationDatetime_conformity(self):
        """
            method used for check the fileCreationDatetime attribute conformity

                return:
                    bool
        """
        fileCreationDatetimeIsConform = False

        if self.fileCreationDatetime is None or self.check_attribute_type_conformity(self.fileCreationDatetime, datetime):
            fileCreationDatetimeIsConform = True

        return fileCreationDatetimeIsConform

    def check_fileModificationDatetime_conformity(self):
        """
            method used for check the fileModificationDatetime attribute conformity

                return:
                    bool
        """
        fileModificationDatetimeIsConform = False

        if self.fileModificationDatetime is None or self.check_attribute_type_conformity(self.fileModificationDatetime, datetime):
            fileModificationDatetimeIsConform = True

        return fileModificationDatetimeIsConform

    def check_fileAccessDatetime_conformity(self):
        """
            method used for check the fileAccessDatetime attribute conformity

                return:
                    bool
        """
        fileAccessDatetimeIsConform = False

        if self.fileAccessDatetime is None or self.check_attribute_type_conformity(self.fileAccessDatetime, datetime):
            fileAccessDatetimeIsConform = True

        return fileAccessDatetimeIsConform

    def check_fileCreationDatetimeIsoFormat_conformity(self):
        """
            method used for check the fileCreationDatetimeIsoFormat attribute conformity

                return:
                    bool
        """
        fileCreationDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.fileCreationDatetimeIsoFormat, str):
            fileCreationDatetimeIsoFormatIsConform = True

        return fileCreationDatetimeIsoFormatIsConform

    def check_fileModificationDatetimeIsoFormat_conformity(self):
        """
            method used for check the fileModificationDatetimeIsoFormat attribute conformity

                return:
                    bool
        """
        fileModificationDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.fileModificationDatetimeIsoFormat, str):
            fileModificationDatetimeIsoFormatIsConform = True

        return fileModificationDatetimeIsoFormatIsConform

    def check_fileAccessDatetimeIsoFormat_conformity(self):
        """
            method used for check the fileAccessDatetimeIsoFormat attribute conformity

                return:
                    bool
        """
        fileAccessDatetimeIsoFormatIsConform = False

        if self.check_attribute_type_conformity(self.fileAccessDatetimeIsoFormat, str):
            fileAccessDatetimeIsoFormatIsConform = True

        return fileAccessDatetimeIsoFormatIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        if MainClass.check_attributes_conformity(self):
            if (self.check_includeChecksum_conformity() and self.check_filePath_conformity()
                    and self.check_fileRealPath_conformity() and self.check_fileDirectory_conformity()
                    and self.check_fileName_conformity() and self.check_fileBaseName_conformity()
                    and self.check_fileExtension_conformity() and self.check_fileSize_conformity()
                    and self.check_filePermissions_conformity() and self.check_fileChecksum_conformity()
                    and self.check_fileExists_conformity() and self.check_fileIsReadable_conformity()
                    and self.check_fileIsWritable_conformity() and self.check_fileIsExecutable_conformity()
                    and self.check_fileIsSymlink_conformity() and self.check_fileCreationDatetime_conformity()
                    and self.check_fileModificationDatetime_conformity() and self.check_fileAccessDatetime_conformity()
                    and self.check_fileCreationDatetimeIsoFormat_conformity() and self.check_fileModificationDatetimeIsoFormat_conformity()
                    and self.check_fileAccessDatetimeIsoFormat_conformity()):
                attributesAreConform = True

        return attributesAreConform

    """restore methods"""
    def restore_file_informations(self, data: dict):
        """
            method used for set the informations of the file from a dict, without search on the disk

                return:
                    bool
        """
        fileDatetimes = {}

        for key in ["filePath", "fileRealPath", "fileDirectory", "fileName", "fileBaseName", "fileExtension", "filePermissions", "fileChecksum"]:
            if self.check_attribute_type_conformity(data[key], str) == False:
                raise TypeError(f"{key} must be str")

        for key in ["fileExists", "fileIsReadable", "fileIsWritable", "fileIsExecutable", "fileIsSymlink"]:
            if self.check_attribute_type_conformity(data[key], bool) == False:
                raise TypeError(f"{key} must be bool")

        if self.check_attribute_type_conformity(data["fileSize"], int) == False:
            raise TypeError("fileSize must be int")

        for key in ["fileCreationDatetimeIsoFormat", "fileModificationDatetimeIsoFormat", "fileAccessDatetimeIsoFormat"]:
            if self.check_attribute_type_conformity(data[key], str) == False:
                raise TypeError(f"{key} must be str")

            fileDatetimes[key] = self.get_utc_datetime_from_iso_format(data[key]) if data[key] != "" else None

        self._filePath = data["filePath"]
        self._fileRealPath = data["fileRealPath"]
        self._fileDirectory = data["fileDirectory"]
        self._fileName = data["fileName"]
        self._fileBaseName = data["fileBaseName"]
        self._fileExtension = data["fileExtension"]
        self._fileSize = data["fileSize"]
        self._filePermissions = data["filePermissions"]
        self._fileChecksum = data["fileChecksum"]
        self._fileExists = data["fileExists"]
        self._fileIsReadable = data["fileIsReadable"]
        self._fileIsWritable = data["fileIsWritable"]
        self._fileIsExecutable = data["fileIsExecutable"]
        self._fileIsSymlink = data["fileIsSymlink"]
        self._fileCreationDatetime = fileDatetimes["fileCreationDatetimeIsoFormat"]
        self._fileModificationDatetime = fileDatetimes["fileModificationDatetimeIsoFormat"]
        self._fileAccessDatetime = fileDatetimes["fileAccessDatetimeIsoFormat"]

        return True

    """refresh methods"""
    def refresh(self):
        """
            method used for search again the informations of the file on the disk

                return:
                    bool (True if the search was done, fileExists allow to know if the file was found)
        """
        success = False

        if self.readOnly == False and self.filePath != "":
            self.filePath = self.filePath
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
                # includeChecksum before filePath: the search uses it
                if "includeChecksum" in updateData.keys():
                    self.includeChecksum = updateData["includeChecksum"]
                    success = True

                if "filePath" in updateData.keys():
                    self.filePath = updateData["filePath"]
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
                    'includeChecksum': self.includeChecksum,
                    'filePath': self.filePath,
                    'fileRealPath': self.fileRealPath,
                    'fileDirectory': self.fileDirectory,
                    'fileName': self.fileName,
                    'fileBaseName': self.fileBaseName,
                    'fileExtension': self.fileExtension,
                    'fileSize': self.fileSize,
                    'filePermissions': self.filePermissions,
                    'fileChecksum': self.fileChecksum,
                    'fileExists': self.fileExists,
                    'fileIsReadable': self.fileIsReadable,
                    'fileIsWritable': self.fileIsWritable,
                    'fileIsExecutable': self.fileIsExecutable,
                    'fileIsSymlink': self.fileIsSymlink,
                    'fileCreationDatetimeIsoFormat': self.fileCreationDatetimeIsoFormat,
                    'fileModificationDatetimeIsoFormat': self.fileModificationDatetimeIsoFormat,
                    'fileAccessDatetimeIsoFormat': self.fileAccessDatetimeIsoFormat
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
                    self.includeChecksum = data['includeChecksum']
                    self.restore_file_informations(data)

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
                includeChecksum: {self.includeChecksum}\n\
                filePath: {self.filePath}\n\
                fileRealPath: {self.fileRealPath}\n\
                fileDirectory: {self.fileDirectory}\n\
                fileName: {self.fileName}\n\
                fileBaseName: {self.fileBaseName}\n\
                fileExtension: {self.fileExtension}\n\
                fileSize: {self.fileSize}\n\
                filePermissions: {self.filePermissions}\n\
                fileChecksum: {self.fileChecksum}\n\
                fileExists: {self.fileExists}\n\
                fileIsReadable: {self.fileIsReadable}\n\
                fileIsWritable: {self.fileIsWritable}\n\
                fileIsExecutable: {self.fileIsExecutable}\n\
                fileIsSymlink: {self.fileIsSymlink}\n\
                fileCreationDatetimeIsoFormat: {self.fileCreationDatetimeIsoFormat}\n\
                fileModificationDatetimeIsoFormat: {self.fileModificationDatetimeIsoFormat}\n\
                fileAccessDatetimeIsoFormat: {self.fileAccessDatetimeIsoFormat}\n")
        else:
            return NOT_CONFORM_TEXT