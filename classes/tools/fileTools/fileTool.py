"""extra import"""
import errno
import hashlib
import json
import os
import shutil
import tempfile
from datetime import datetime
from pathlib import Path

"""core imports"""
from globalValues import FILE_CHUNK_SIZE
from globalValues import PERMISSIONS_MASK
from classes.tools.timeTools.timeTool import TimeTool
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of file tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a file tool"

class FileTool(Tool):
    """
        class contained all basic information/functionality of a file tool:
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

                tool informations:
                    toolId: id of the tool (int)
                    toolType: category/type of the tool (str: fileTool)
                    toolName: name of the tool (str: FileTool)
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
                    check methods:
                        check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)

                    init methods:
                        __init_from_dict__: method used for initialize the class from a dict (return: FileTool)
                        __init_from_json__: method used for initialize the class from json value (return: FileTool)
                        __init_from_bytes__: method used for initialize the class from bytes value (return: FileTool)

                    check methods:
                        file_exists: method used for check if a file exists on disk (return: bool)

                    get methods:
                        get_file_path: method used for get the normalized absolute file path (return: str)
                        get_file_directory: method used for get the parent directory absolute path (return: str)
                        get_file_name: method used for get the file name with or without extension (return: str)
                        get_file_extension: method used for get the file extension (return: str)
                        get_file_size: method used for get the file size in bytes (return: int)
                        get_file_permissions: method used for get the octal permission string of the file (return: str)
                        get_file_creation_datetime: method used for get the file creation datetime, in UTC (return: datetime)
                        get_file_modification_datetime: method used for get the file last modification datetime, in UTC (return: datetime)
                        get_file_access_datetime: method used for get the file last access datetime, in UTC (return: datetime)
                        get_file_checksum: method used for compute the SHA-256 checksum of the file content (return: str)
                        get_file_metadata: method used for get all metadata of the file (return: dict)

                    is methods:
                        is_file_readable: method used for know if the file is readable (return: bool)
                        is_file_writable: method used for know if the file is writable (return: bool)
                        is_file_executable: method used for know if the file is executable (return: bool)
                        is_file_symlink: method used for know if the file is a symbolic link (return: bool)
                        is_case_rename: method used for know if the destination is the same file with only the case of the name changed (return: bool)

                    read methods:
                        read_file: method used for read text content from the file (return: str)

                    write methods:
                        write_file: method used for write text content to the file (return: bool)
                        append_file: method used for append text content to the file (return: bool)

                    file manipulation methods:
                        rename_file: method used for rename the file in its parent directory (return: bool)
                        copy_file: method used for copy the file to a destination path (return: bool)
                        move_file: method used for move the file to a destination path (return: bool)
                        delete_file: method used for delete the file from disk (return: bool)
    """

    def __init__(self, toolId: int = 1, toolType: str = "fileTool", toolName: str = "FileTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "FileTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "FileTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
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
    """init methods"""
    @staticmethod
    def __init_from_dict__(data: dict):
        """
            method used for init the class from a dict

                return:
                    FileTool
        """
        self = False

        try:
            if FileTool.check_attribute_type_conformity(data, dict):
                try:
                    self = FileTool(
                        id=data["id"],
                        toolId=data["toolId"],
                        toolType=data["toolType"],
                        toolName=data["toolName"],
                        toolVersion=data["toolVersion"],
                        toolConfig=data["toolConfig"],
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
                    FileTool
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = FileTool.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    FileTool
        """
        self = dictData = False

        try:
            if FileTool.check_attribute_type_conformity(data, bytes):
                self = FileTool.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    """check methods"""
    @staticmethod
    def file_exists(filePath: str):
        """
            method used for check if a file exists on disk

                return:
                    bool
        """
        exists = False

        if FileTool.check_attribute_type_conformity(filePath, str) and filePath.strip() != "":
            try:
                exists = Path(filePath).is_file()
            except Exception:
                exists = False

        return exists

    """get methods"""
    @staticmethod
    def get_file_path(filePath: str):
        """
            method used for get the normalized absolute file path

                return:
                    str
        """
        resolved = ""

        if FileTool.check_attribute_type_conformity(filePath, str) and filePath.strip() != "":
            resolved = str(Path(filePath).expanduser().resolve(strict=False))

        return resolved

    @staticmethod
    def get_file_directory(filePath: str):
        """
            method used for get the parent directory absolute path

                return:
                    str
        """
        directory = ""

        if FileTool.check_attribute_type_conformity(filePath, str) and filePath.strip() != "":
            directory = str(Path(filePath).expanduser().resolve(strict=False).parent)

        return directory

    @staticmethod
    def get_file_name(filePath: str, withExtension: bool = True):
        """
            method used for get the file name with or without extension

                return:
                    str
        """
        name = ""

        if (FileTool.check_attribute_type_conformity(filePath, str) and filePath.strip() != ""
                and FileTool.check_attribute_type_conformity(withExtension, bool)):
            pathObj = Path(filePath)
            name = pathObj.name if withExtension else pathObj.stem

        return name

    @staticmethod
    def get_file_extension(filePath: str):
        """
            method used for get the file extension

                return:
                    str
        """
        ext = ""

        if FileTool.check_attribute_type_conformity(filePath, str) and filePath.strip() != "":
            ext = Path(filePath).suffix

        return ext

    @staticmethod
    def get_file_size(filePath: str):
        """
            method used for get the file size in bytes

                return:
                    int
        """
        size = -1

        if FileTool.file_exists(filePath):
            try:
                size = Path(filePath).stat().st_size
            except Exception:
                size = -1

        return size

    @staticmethod
    def get_file_permissions(filePath: str):
        """
            method used for get the octal permission string of the file

                return:
                    str
        """
        perms = ""

        if FileTool.file_exists(filePath):
            try:
                perms = oct(Path(filePath).stat().st_mode & PERMISSIONS_MASK)
            except Exception:
                perms = ""

        return perms

    @staticmethod
    def get_file_creation_datetime(filePath: str):
        """
            method used for get the file creation datetime, in UTC

                return:
                    datetime
        """
        createdDt = None

        if FileTool.file_exists(filePath):
            try:
                stats = Path(filePath).stat()
                timestamp = getattr(stats, "st_birthtime", stats.st_ctime)
                createdDt = TimeTool.timestamp_to_utc_datetime(timestamp)
            except Exception:
                createdDt = None

        return createdDt

    @staticmethod
    def get_file_modification_datetime(filePath: str):
        """
            method used for get the file last modification datetime, in UTC

                return:
                    datetime
        """
        modifiedDt = None

        if FileTool.file_exists(filePath):
            try:
                modifiedDt = TimeTool.timestamp_to_utc_datetime(Path(filePath).stat().st_mtime)
            except Exception:
                modifiedDt = None

        return modifiedDt

    @staticmethod
    def get_file_access_datetime(filePath: str):
        """
            method used for get the file last access datetime, in UTC

                return:
                    datetime
        """
        accessedDt = None

        if FileTool.file_exists(filePath):
            try:
                accessedDt = TimeTool.timestamp_to_utc_datetime(Path(filePath).stat().st_atime)
            except Exception:
                accessedDt = None

        return accessedDt

    @staticmethod
    def get_file_checksum(filePath: str):
        """
            method used for compute the SHA-256 checksum of the file content

                return:
                    str
        """
        digest = ""

        if FileTool.file_exists(filePath):
            try:
                hasher = hashlib.sha256()
                with Path(filePath).open("rb") as fileHandle:
                    for chunk in iter(lambda: fileHandle.read(FILE_CHUNK_SIZE), b""):
                        hasher.update(chunk)
                digest = hasher.hexdigest()
            except Exception:
                digest = ""

        return digest

    @staticmethod
    def get_file_metadata(filePath: str, includeChecksum: bool = False):
        """
            method used for get all metadata of the file

                return:
                    dict
        """
        metadata = {}

        if FileTool.file_exists(filePath) and FileTool.check_attribute_type_conformity(includeChecksum, bool):
            createdDt = FileTool.get_file_creation_datetime(filePath)
            modifiedDt = FileTool.get_file_modification_datetime(filePath)
            accessedDt = FileTool.get_file_access_datetime(filePath)

            if createdDt is not None and modifiedDt is not None and accessedDt is not None:
                metadata = {
                    "fileName": FileTool.get_file_name(filePath, withExtension=True),
                    "baseName": FileTool.get_file_name(filePath, withExtension=False),
                    "extension": FileTool.get_file_extension(filePath),
                    "filePath": FileTool.get_file_path(filePath),
                    "directoryPath": FileTool.get_file_directory(filePath),
                    "size": FileTool.get_file_size(filePath),
                    "permissions": FileTool.get_file_permissions(filePath),
                    "isReadable": FileTool.is_file_readable(filePath),
                    "isWritable": FileTool.is_file_writable(filePath),
                    "isExecutable": FileTool.is_file_executable(filePath),
                    "isSymlink": FileTool.is_file_symlink(filePath),
                    "creationDatetime": createdDt,
                    "creationDatetimeIsoFormat": createdDt.isoformat(),
                    "modificationDatetime": modifiedDt,
                    "modificationDatetimeIsoFormat": modifiedDt.isoformat(),
                    "accessDatetime": accessedDt,
                    "accessDatetimeIsoFormat": accessedDt.isoformat(),
                }

                if includeChecksum:
                    metadata["checksum"] = FileTool.get_file_checksum(filePath)

        return metadata

    """is methods"""
    @staticmethod
    def is_file_readable(filePath: str):
        """
            method used for know if the file is readable

                return:
                    bool
        """
        readable = False

        if FileTool.file_exists(filePath):
            readable = os.access(filePath, os.R_OK)

        return readable

    @staticmethod
    def is_file_writable(filePath: str):
        """
            method used for know if the file is writable

                return:
                    bool
        """
        writable = False

        if FileTool.file_exists(filePath):
            writable = os.access(filePath, os.W_OK)

        return writable

    @staticmethod
    def is_file_executable(filePath: str):
        """
            method used for know if the file is executable

                return:
                    bool
        """
        executable = False

        if FileTool.file_exists(filePath):
            executable = os.access(filePath, os.X_OK)

        return executable

    @staticmethod
    def is_file_symlink(filePath: str):
        """
            method used for know if the file is a symbolic link

                return:
                    bool
        """
        symlink = False

        if FileTool.check_attribute_type_conformity(filePath, str) and filePath.strip() != "":
            try:
                symlink = Path(filePath).is_symlink()
            except Exception:
                symlink = False

        return symlink

    @staticmethod
    def is_case_rename(sourcePath: str, destinationPath: str):
        """
            method used for know if the destination is the same file with only the case of the name changed
            (on Windows and macOS "a.txt" and "A.txt" are the same file)

                return:
                    bool
        """
        caseRename = False

        if FileTool.file_exists(sourcePath) and FileTool.file_exists(destinationPath):
            source = Path(sourcePath)
            dest = Path(destinationPath)

            try:
                caseRename = (source.name != dest.name and source.name.lower() == dest.name.lower()
                              and source.parent.samefile(dest.parent) and source.samefile(dest))
            except Exception:
                caseRename = False

        return caseRename

    """read methods"""
    @staticmethod
    def read_file(filePath: str, encoding: str = BYTES_ENCODING):
        """
            method used for read text content from the file

                return:
                    str
        """
        content = False

        if FileTool.file_exists(filePath) and FileTool.check_attribute_type_conformity(encoding, str):
            try:
                content = Path(filePath).read_text(encoding=encoding)
            except Exception:
                content = False

        return content

    """write methods"""
    @staticmethod
    def write_file(filePath: str, content: str, encoding: str = BYTES_ENCODING, overwrite: bool = True):
        """
            method used for write text content to the file

                return:
                    bool
        """
        success = False

        if (FileTool.check_attribute_type_conformity(filePath, str) and filePath.strip() != ""
                and FileTool.check_attribute_type_conformity(content, str)
                and FileTool.check_attribute_type_conformity(encoding, str)
                and FileTool.check_attribute_type_conformity(overwrite, bool)):
            target = Path(filePath)
            if not overwrite and target.exists():
                return False

            try:
                # encoded before the opening: a failure never empties the file, and the line endings are kept on all systems
                encodedContent = content.encode(encoding)
                target.write_bytes(encodedContent)
                success = True
            except Exception:
                success = False

        return success

    @staticmethod
    def append_file(filePath: str, content: str, encoding: str = BYTES_ENCODING):
        """
            method used for append text content to the file

                return:
                    bool
        """
        success = False

        if (FileTool.file_exists(filePath)
                and FileTool.check_attribute_type_conformity(content, str)
                and FileTool.check_attribute_type_conformity(encoding, str)):
            try:
                with Path(filePath).open("a", encoding=encoding, newline="") as fileHandle:
                    fileHandle.write(content)
                success = True
            except Exception:
                success = False

        return success

    """file manipulation methods"""
    @staticmethod
    def rename_file(filePath: str, newName: str, overwrite: bool = False):
        """
            method used for rename the file in its parent directory

                return:
                    bool
        """
        success = False

        if (FileTool.file_exists(filePath)
                and FileTool.check_attribute_type_conformity(newName, str)
                and newName.strip() != ""
                and FileTool.check_attribute_type_conformity(overwrite, bool)):
            if "/" in newName or "\\" in newName or ":" in newName or newName in (".", ".."):
                return False

            try:
                source = Path(filePath).resolve(strict=True)
                target = source.parent / newName

                if target.exists() and not FileTool.is_case_rename(str(source), str(target)):
                    if not overwrite or not target.is_file() or target.samefile(source):
                        return False

                os.replace(source, target)
                success = True
            except Exception:
                success = False

        return success

    @staticmethod
    def copy_file(sourcePath: str, destinationPath: str, overwrite: bool = False):
        """
            method used for copy the file to a destination path

                return:
                    bool
        """
        success = False

        if (FileTool.file_exists(sourcePath)
                and FileTool.check_attribute_type_conformity(destinationPath, str)
                and destinationPath.strip() != ""
                and FileTool.check_attribute_type_conformity(overwrite, bool)):
            dest = Path(destinationPath)
            if dest.exists() and (not overwrite or not dest.is_file()):
                return False

            try:
                shutil.copy2(str(sourcePath), str(dest))
                success = True
            except Exception:
                success = False

        return success

    @staticmethod
    def move_file(sourcePath: str, destinationPath: str, overwrite: bool = False):
        """
            method used for move the file to a destination path

                return:
                    bool
        """
        success = False

        if (FileTool.file_exists(sourcePath)
                and FileTool.check_attribute_type_conformity(destinationPath, str)
                and destinationPath.strip() != ""
                and FileTool.check_attribute_type_conformity(overwrite, bool)):
            source = Path(sourcePath)
            dest = Path(destinationPath)

            try:
                if dest.exists() and not FileTool.is_case_rename(sourcePath, destinationPath):
                    if not overwrite or not dest.is_file() or dest.samefile(source):
                        return False

                try:
                    os.replace(source, dest)
                except OSError as error:
                    if error.errno != errno.EXDEV:
                        raise error

                    # other disk: complete copy next to the destination before the replacement
                    with tempfile.TemporaryDirectory(dir=dest.parent) as tempDirectory:
                        tempFile = Path(tempDirectory) / dest.name
                        shutil.copy2(source, tempFile, follow_symlinks=False)
                        os.replace(tempFile, dest)
                    source.unlink()

                success = True
            except Exception:
                success = False

        return success

    @staticmethod
    def delete_file(filePath: str):
        """
            method used for delete the file from disk

                return:
                    bool
        """
        success = False

        if FileTool.file_exists(filePath):
            try:
                Path(filePath).unlink()
                success = True
            except Exception:
                success = False

        return success