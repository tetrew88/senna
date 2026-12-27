"""extra import"""
import errno
import json
import os
import shutil
import stat
import uuid
from datetime import datetime
from pathlib import Path

"""core imports"""
from globalValues import PERMISSIONS_MASK
from globalValues import WINDOWS_JUNCTION_TAG
from classes.tools.timeTools.timeTool import TimeTool
from classes.tools.tool import *

"""basic values"""
BASIC_DESCRIPTION = "instance of folder tool"
BASIC_CLASS_DESCRIPTION = "class contained all basic information/functinality of a folder tool"

class FolderTool(Tool):
    """
        class contained all basic information/functionality of a folder tool:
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
                    toolType: category/type of the tool (str: folderTool)
                    toolName: name of the tool (str: FolderTool)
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
                        __init_from_dict__: method used for initialize the class from a dict (return: FolderTool)
                        __init_from_json__: method used for initialize the class from json value (return: FolderTool)
                        __init_from_bytes__: method used for initialize the class from bytes value (return: FolderTool)

                    check methods:
                        folder_exists: method used for check if a folder exists on disk (return: bool)
                        path_exists: method used for check if something (folder, file or link, even a broken link) already uses a path (return: bool)

                    get methods:
                        normalize_path: method used for get the absolute path of a folder without follow the link (return: str)
                        get_folder_path: method used for get the real absolute folder path, the target of the link if the folder is a link (return: str)
                        get_folder_parent_directory: method used for get the parent directory absolute path (return: str)
                        get_folder_name: method used for get the folder name, "" for the root of a disk (return: str)
                        get_folder_permissions: method used for get the octal permission string of the folder (return: str)
                        get_folder_creation_datetime: method used for get the folder creation datetime, in UTC (return: datetime)
                        get_folder_modification_datetime: method used for get the folder last modification datetime, in UTC (return: datetime)
                        get_folder_access_datetime: method used for get the folder last access datetime, in UTC (return: datetime)
                        get_folder_metadata: method used for get all metadata of the folder (return: dict)

                    is methods:
                        is_folder_readable: method used for know if the content of the folder can be listed (the folder is really opened: works on all systems) (return: bool)
                        is_folder_writable: method used for know if the folder is writable (on Windows: the specific rights of the user are not checked) (return: bool)
                        is_folder_traversable: method used for know if the elements of the folder can be reached (on Windows: the specific rights of the user are not checked) (return: bool)
                        is_folder_empty: method used for know if the folder contains nothing (False if the folder can not be read) (return: bool)
                        is_folder_symlink: method used for know if the path is a symbolic link (return: bool)
                        is_folder_junction: method used for know if the path is a Windows junction (always False on the other systems) (return: bool)
                        is_folder_link: method used for know if the path is a link: symbolic link or Windows junction (return: bool)
                        is_same_folder: method used for know if two paths are the same folder of the disk, the links are followed (return: bool)
                        is_path_inside_folder: method used for know if a path is inside a folder, at any level (the path does not need to exist) (return: bool)
                        is_folder_root: method used for know if the folder is the root of a disk or the place where a disk is mounted (return: bool)
                        is_folder_protected: method used for know if the folder must never be renamed, moved or deleted (return: bool)
                        is_case_rename: method used for know if the destination is the same folder with only the case of the name changed (return: bool)

                    content methods:
                        read_folder_entries: method used for read the direct elements of a folder, separated in files and subfolders (return: dict)
                        explore_folder: method used for read all the elements of a folder and of its subfolders (return: dict)
                        get_folder_files: method used for get the sorted paths of the files of the folder (return: list)
                        get_folder_subfolders: method used for get the sorted paths of the subfolders of the folder (return: list)
                        analyze_folder: method used for compute the size and count the files and the subfolders of the folder, at all the levels (return: dict)
                        get_folder_size: method used for get the size in bytes of all the files of the folder, at all the levels (it can be long on a big folder) (return: int)
                        get_folder_file_count: method used for get the number of files of the folder, at all the levels (it can be long on a big folder) (return: int)
                        get_folder_subfolder_count: method used for get the number of subfolders of the folder, at all the levels (it can be long on a big folder) (return: int)

                    folder manipulation methods:
                        create_folder: method used for create an empty folder, refused if the path is already used (return: bool)
                        rename_folder: method used for rename the folder in its parent directory, refused if the new name is already used (return: bool)
                        copy_folder: method used for copy the folder and all its content to a destination path (return: bool)
                        move_folder: method used for move the folder and all its content to a destination path (return: bool)
                        delete_folder: method used for delete the folder from disk (return: bool)

                    manipulation protection methods:
                        contains_junction: method used for know if a subfolder is a Windows junction, at any level (return: bool)
                        contains_mounted_disk: method used for know if a disk is mounted in a subfolder, at any level (return: bool)
                        retry_read_only_deletion: method used by delete_folder for retry the deletion of an element refused by Windows because it is read-only (return: None)
    """

    def __init__(self, toolId: int = 1, toolType: str = "folderTool", toolName: str = "FolderTool", toolVersion: str = "1.0.0", toolConfig: dict = None, id: int = 0, readOnly: bool = True, classType: str = "FolderTool", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "FolderTool", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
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
                    FolderTool
        """
        self = False

        try:
            if FolderTool.check_attribute_type_conformity(data, dict):
                try:
                    self = FolderTool(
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
                    FolderTool
        """
        self = dictData = False

        try:
            dictData = json.loads(data)

            self = FolderTool.__init_from_dict__(dictData)

        except Exception as error:
            raise error

        return self

    @staticmethod
    def __init_from_bytes__(data):
        """
            method used for init the class from a bytes value

                return:
                    FolderTool
        """
        self = dictData = False

        try:
            if FolderTool.check_attribute_type_conformity(data, bytes):
                self = FolderTool.__init_from_json__(data.decode(BYTES_ENCODING))
            else:
                raise TypeError("data must be bytes")

        except Exception as error:
            raise error

        return self

    """check methods"""
    @staticmethod
    def folder_exists(folderPath: str):
        """
            method used for check if a folder exists on disk

                return:
                    bool
        """
        exists = False
        path = FolderTool.normalize_path(folderPath)

        if path != "":
            try:
                exists = Path(path).is_dir()
            except Exception:
                exists = False

        return exists

    @staticmethod
    def path_exists(path: str):
        """
            method used for check if something (folder, file or link, even a broken link) already uses a path
            (a path which can not be checked is considered as used: nothing is ever written on it)

                return:
                    bool
        """
        exists = True
        normalizedPath = FolderTool.normalize_path(path)

        if normalizedPath != "":
            try:
                os.lstat(normalizedPath)
            except FileNotFoundError:
                exists = False
            except Exception:
                exists = True

        return exists

    """get methods"""
    @staticmethod
    def normalize_path(folderPath: str):
        """
            method used for get the absolute path of a folder without follow the link
            (get_folder_path give the path of the target of the link)

                return:
                    str
        """
        normalizedPath = ""

        if FolderTool.check_attribute_type_conformity(folderPath, str) and folderPath.strip() != "":
            try:
                path = Path(folderPath)

                # only "~" alone is the user directory: "~archive" is a valid folder name
                if path.parts[:1] == ("~",):
                    path = path.expanduser()

                path = path.absolute()

                if path.name in ("", ".."):
                    normalizedPath = str(path.resolve(strict=False))
                else:
                    normalizedPath = str(path.parent.resolve(strict=False) / path.name)
            except Exception:
                normalizedPath = ""

        return normalizedPath

    @staticmethod
    def get_folder_path(folderPath: str):
        """
            method used for get the real absolute folder path, the target of the link if the folder is a link

                return:
                    str
        """
        resolved = ""
        path = FolderTool.normalize_path(folderPath)

        if path != "":
            try:
                resolved = str(Path(path).resolve(strict=False))
            except Exception:
                resolved = ""

        return resolved

    @staticmethod
    def get_folder_parent_directory(folderPath: str):
        """
            method used for get the parent directory absolute path

                return:
                    str
        """
        parentDirectory = ""
        path = FolderTool.normalize_path(folderPath)

        if path != "":
            parentDirectory = str(Path(path).parent)

        return parentDirectory

    @staticmethod
    def get_folder_name(folderPath: str):
        """
            method used for get the folder name, "" for the root of a disk

                return:
                    str
        """
        name = ""
        path = FolderTool.normalize_path(folderPath)

        if path != "":
            name = Path(path).name

        return name

    @staticmethod
    def get_folder_permissions(folderPath: str):
        """
            method used for get the octal permission string of the folder

                return:
                    str
        """
        perms = ""

        if FolderTool.folder_exists(folderPath):
            try:
                perms = oct(Path(FolderTool.normalize_path(folderPath)).stat().st_mode & PERMISSIONS_MASK)
            except Exception:
                perms = ""

        return perms

    @staticmethod
    def get_folder_creation_datetime(folderPath: str):
        """
            method used for get the folder creation datetime, in UTC

                return:
                    datetime
        """
        createdDt = None

        if FolderTool.folder_exists(folderPath):
            try:
                stats = Path(FolderTool.normalize_path(folderPath)).stat()
                timestamp = getattr(stats, "st_birthtime", stats.st_ctime)
                createdDt = TimeTool.timestamp_to_utc_datetime(timestamp)
            except Exception:
                createdDt = None

        return createdDt

    @staticmethod
    def get_folder_modification_datetime(folderPath: str):
        """
            method used for get the folder last modification datetime, in UTC

                return:
                    datetime
        """
        modifiedDt = None

        if FolderTool.folder_exists(folderPath):
            try:
                modifiedDt = TimeTool.timestamp_to_utc_datetime(Path(FolderTool.normalize_path(folderPath)).stat().st_mtime)
            except Exception:
                modifiedDt = None

        return modifiedDt

    @staticmethod
    def get_folder_access_datetime(folderPath: str):
        """
            method used for get the folder last access datetime, in UTC

                return:
                    datetime
        """
        accessedDt = None

        if FolderTool.folder_exists(folderPath):
            try:
                accessedDt = TimeTool.timestamp_to_utc_datetime(Path(FolderTool.normalize_path(folderPath)).stat().st_atime)
            except Exception:
                accessedDt = None

        return accessedDt

    @staticmethod
    def get_folder_metadata(folderPath: str, includeContent: bool = False):
        """
            method used for get all metadata of the folder
            (includeContent read all the subfolders: it can be long on a big folder)

                return:
                    dict
        """
        metadata = {}

        if FolderTool.folder_exists(folderPath) and FolderTool.check_attribute_type_conformity(includeContent, bool):
            createdDt = FolderTool.get_folder_creation_datetime(folderPath)
            modifiedDt = FolderTool.get_folder_modification_datetime(folderPath)
            accessedDt = FolderTool.get_folder_access_datetime(folderPath)

            if createdDt is not None and modifiedDt is not None and accessedDt is not None:
                metadata = {
                    "folderName": FolderTool.get_folder_name(folderPath),
                    "folderPath": FolderTool.get_folder_path(folderPath),
                    "parentDirectory": FolderTool.get_folder_parent_directory(folderPath),
                    "permissions": FolderTool.get_folder_permissions(folderPath),
                    "isReadable": FolderTool.is_folder_readable(folderPath),
                    "isWritable": FolderTool.is_folder_writable(folderPath),
                    "isTraversable": FolderTool.is_folder_traversable(folderPath),
                    "isLink": FolderTool.is_folder_link(folderPath),
                    "isEmpty": FolderTool.is_folder_empty(folderPath),
                    "creationDatetime": createdDt,
                    "creationDatetimeIsoFormat": createdDt.isoformat(),
                    "modificationDatetime": modifiedDt,
                    "modificationDatetimeIsoFormat": modifiedDt.isoformat(),
                    "accessDatetime": accessedDt,
                    "accessDatetimeIsoFormat": accessedDt.isoformat(),
                }

                if includeContent:
                    metadata.update(FolderTool.analyze_folder(folderPath))

        return metadata

    """is methods"""
    @staticmethod
    def is_folder_readable(folderPath: str):
        """
            method used for know if the content of the folder can be listed (the folder is really opened: works on all systems)

                return:
                    bool
        """
        readable = False

        if FolderTool.folder_exists(folderPath):
            try:
                with os.scandir(FolderTool.normalize_path(folderPath)):
                    readable = True
            except Exception:
                readable = False

        return readable

    @staticmethod
    def is_folder_writable(folderPath: str):
        """
            method used for know if the folder is writable (on Windows: the specific rights of the user are not checked)

                return:
                    bool
        """
        writable = False

        if FolderTool.folder_exists(folderPath):
            writable = os.access(FolderTool.normalize_path(folderPath), os.W_OK)

        return writable

    @staticmethod
    def is_folder_traversable(folderPath: str):
        """
            method used for know if the elements of the folder can be reached (on Windows: the specific rights of the user are not checked)

                return:
                    bool
        """
        traversable = False

        if FolderTool.folder_exists(folderPath):
            traversable = os.access(FolderTool.normalize_path(folderPath), os.X_OK)

        return traversable

    @staticmethod
    def is_folder_empty(folderPath: str):
        """
            method used for know if the folder contains nothing (False if the folder can not be read)

                return:
                    bool
        """
        empty = False

        if FolderTool.folder_exists(folderPath):
            try:
                with os.scandir(FolderTool.normalize_path(folderPath)) as entries:
                    empty = next(entries, None) is None
            except Exception:
                empty = False

        return empty

    @staticmethod
    def is_folder_symlink(folderPath: str):
        """
            method used for know if the path is a symbolic link

                return:
                    bool
        """
        symlink = False
        path = FolderTool.normalize_path(folderPath)

        if path != "":
            try:
                symlink = Path(path).is_symlink()
            except Exception:
                symlink = False

        return symlink

    @staticmethod
    def is_folder_junction(folderPath: str):
        """
            method used for know if the path is a Windows junction (always False on the other systems)

                return:
                    bool
        """
        junction = False
        path = FolderTool.normalize_path(folderPath)

        if path != "":
            try:
                # st_reparse_tag exists only on Windows
                junction = getattr(os.lstat(path), "st_reparse_tag", 0) == WINDOWS_JUNCTION_TAG
            except Exception:
                junction = False

        return junction

    @staticmethod
    def is_folder_link(folderPath: str):
        """
            method used for know if the path is a link: symbolic link or Windows junction

                return:
                    bool
        """
        return FolderTool.is_folder_symlink(folderPath) or FolderTool.is_folder_junction(folderPath)

    @staticmethod
    def is_same_folder(firstPath: str, secondPath: str):
        """
            method used for know if two paths are the same folder of the disk, the links are followed

                return:
                    bool
        """
        sameFolder = False

        if FolderTool.folder_exists(firstPath) and FolderTool.folder_exists(secondPath):
            try:
                sameFolder = os.path.samefile(FolderTool.normalize_path(firstPath), FolderTool.normalize_path(secondPath))
            except Exception:
                sameFolder = False

        return sameFolder

    @staticmethod
    def is_path_inside_folder(path: str, folderPath: str):
        """
            method used for know if a path is inside a folder, at any level (the path does not need to exist)

                return:
                    bool
        """
        inside = False
        normalizedPath = FolderTool.normalize_path(path)

        if normalizedPath != "" and FolderTool.folder_exists(folderPath):
            for parent in Path(normalizedPath).parents:
                if FolderTool.is_same_folder(str(parent), folderPath):
                    inside = True

        return inside

    @staticmethod
    def is_folder_root(folderPath: str):
        """
            method used for know if the folder is the root of a disk or the place where a disk is mounted

                return:
                    bool
        """
        root = False
        path = FolderTool.get_folder_path(folderPath)

        if path != "":
            try:
                root = path == Path(path).anchor or os.path.ismount(path)
            except Exception:
                root = False

        return root

    @staticmethod
    def is_folder_protected(folderPath: str):
        """
            method used for know if the folder must never be renamed, moved or deleted
            (root of a disk, user directory, or folder which contains the user directory)
            (if the user directory can not be found, all the folders are protected)

                return:
                    bool
        """
        protected = True

        try:
            userDirectory = str(Path.home())

            if FolderTool.folder_exists(userDirectory):
                protected = (FolderTool.is_folder_root(folderPath)
                             or FolderTool.is_same_folder(userDirectory, folderPath)
                             or FolderTool.is_path_inside_folder(FolderTool.get_folder_path(userDirectory), folderPath))
        except Exception:
            protected = True

        return protected

    @staticmethod
    def is_case_rename(sourcePath: str, destinationPath: str):
        """
            method used for know if the destination is the same folder with only the case of the name changed
            (on Windows and macOS "archive" and "Archive" are the same folder)

                return:
                    bool
        """
        caseRename = False

        if FolderTool.is_same_folder(sourcePath, destinationPath):
            source = Path(FolderTool.normalize_path(sourcePath))
            dest = Path(FolderTool.normalize_path(destinationPath))

            caseRename = (source.name != dest.name and source.name.lower() == dest.name.lower()
                          and FolderTool.is_same_folder(str(source.parent), str(dest.parent)))

        return caseRename

    """content methods"""
    @staticmethod
    def read_folder_entries(folderPath: str):
        """
            method used for read the direct elements of a folder, separated in files and subfolders
            (a link is never followed: a link to a folder is given in the subfolders)

                return:
                    dict (False if the folder can not be read)
        """
        entries = False

        if FolderTool.folder_exists(folderPath):
            path = FolderTool.normalize_path(folderPath)

            try:
                files = []
                subfolders = []

                for name in sorted(os.listdir(path)):
                    elementPath = str(Path(path) / name)

                    if os.path.isdir(elementPath):
                        subfolders.append(elementPath)
                    else:
                        files.append(elementPath)

                entries = {"files": files, "subfolders": subfolders}
            except Exception:
                entries = False

        return entries

    @staticmethod
    def explore_folder(folderPath: str):
        """
            method used for read all the elements of a folder and of its subfolders
            (the links are listed but never opened: a link to a parent folder can not create an infinite loop)
            (isComplete is False if a subfolder can not be read)

                return:
                    dict (False if the folder can not be read)
        """
        content = FolderTool.read_folder_entries(folderPath)

        if content != False:
            content["isComplete"] = True
            foldersToRead = list(content["subfolders"])

            while len(foldersToRead) > 0:
                currentFolder = foldersToRead.pop()

                if not FolderTool.is_folder_link(currentFolder):
                    entries = FolderTool.read_folder_entries(currentFolder)

                    if entries != False:
                        content["files"].extend(entries["files"])
                        content["subfolders"].extend(entries["subfolders"])
                        foldersToRead.extend(entries["subfolders"])
                    else:
                        content["isComplete"] = False

        return content

    @staticmethod
    def get_folder_files(folderPath: str, recursive: bool = False):
        """
            method used for get the sorted paths of the files of the folder
            (recursive read also all the subfolders, those which can not be read are ignored)

                return:
                    list (False if the folder can not be read)
        """
        files = False

        if FolderTool.check_attribute_type_conformity(recursive, bool):
            if recursive:
                content = FolderTool.explore_folder(folderPath)
            else:
                content = FolderTool.read_folder_entries(folderPath)

            if content != False:
                files = sorted(content["files"])

        return files

    @staticmethod
    def get_folder_subfolders(folderPath: str, recursive: bool = False):
        """
            method used for get the sorted paths of the subfolders of the folder
            (recursive read also all the subfolders, those which can not be read are listed but not opened)

                return:
                    list (False if the folder can not be read)
        """
        subfolders = False

        if FolderTool.check_attribute_type_conformity(recursive, bool):
            if recursive:
                content = FolderTool.explore_folder(folderPath)
            else:
                content = FolderTool.read_folder_entries(folderPath)

            if content != False:
                subfolders = sorted(content["subfolders"])

        return subfolders

    @staticmethod
    def analyze_folder(folderPath: str):
        """
            method used for compute the size and count the files and the subfolders of the folder, at all the levels
            (it can be long on a big folder; the target of a link is never counted)
            (contentIsComplete is False if an element can not be read: the values are then a minimum)

                return:
                    dict (size, fileCount, subfolderCount: -1 if the folder can not be read)
        """
        analysis = {"size": -1, "fileCount": -1, "subfolderCount": -1, "contentIsComplete": False}
        content = FolderTool.explore_folder(folderPath)

        if content != False:
            size = 0
            isComplete = content["isComplete"]

            for filePath in content["files"]:
                try:
                    size += os.lstat(filePath).st_size
                except Exception:
                    isComplete = False

            analysis = {
                "size": size,
                "fileCount": len(content["files"]),
                "subfolderCount": len(content["subfolders"]),
                "contentIsComplete": isComplete
            }

        return analysis

    @staticmethod
    def get_folder_size(folderPath: str):
        """
            method used for get the size in bytes of all the files of the folder, at all the levels (it can be long on a big folder)

                return:
                    int
        """
        return FolderTool.analyze_folder(folderPath)["size"]

    @staticmethod
    def get_folder_file_count(folderPath: str):
        """
            method used for get the number of files of the folder, at all the levels (it can be long on a big folder)

                return:
                    int
        """
        return FolderTool.analyze_folder(folderPath)["fileCount"]

    @staticmethod
    def get_folder_subfolder_count(folderPath: str):
        """
            method used for get the number of subfolders of the folder, at all the levels (it can be long on a big folder)

                return:
                    int
        """
        return FolderTool.analyze_folder(folderPath)["subfolderCount"]

    """folder manipulation methods"""
    @staticmethod
    def create_folder(folderPath: str, createParents: bool = False):
        """
            method used for create an empty folder, refused if the path is already used
            (createParents create also the missing parent folders)

                return:
                    bool
        """
        success = False
        path = FolderTool.normalize_path(folderPath)

        if path != "" and FolderTool.check_attribute_type_conformity(createParents, bool):
            try:
                Path(path).mkdir(parents=createParents, exist_ok=False)
                success = True
            except Exception:
                success = False

        return success

    @staticmethod
    def rename_folder(folderPath: str, newName: str):
        """
            method used for rename the folder in its parent directory, refused if the new name is already used
            (if the folder is a link, the link is renamed, not its target)

                return:
                    bool
        """
        success = False

        if (FolderTool.folder_exists(folderPath)
                and FolderTool.check_attribute_type_conformity(newName, str)
                and newName.strip() != ""):
            if "/" in newName or "\\" in newName or ":" in newName or newName in (".", ".."):
                return False

            if not FolderTool.is_folder_protected(folderPath):
                source = Path(FolderTool.normalize_path(folderPath))
                target = source.parent / newName

                if not FolderTool.path_exists(str(target)) or FolderTool.is_case_rename(str(source), str(target)):
                    try:
                        os.rename(source, target)
                        success = True
                    except Exception:
                        success = False

        return success

    @staticmethod
    def copy_folder(sourcePath: str, destinationPath: str):
        """
            method used for copy the folder and all its content to a destination path
            (refused if the destination is already used, if it is inside the folder, or if the folder contains a Windows junction)
            (the symbolic links are copied as links; a failed copy leaves nothing at the destination)

                return:
                    bool
        """
        success = False

        if FolderTool.folder_exists(sourcePath) and not FolderTool.path_exists(destinationPath):
            source = Path(FolderTool.normalize_path(sourcePath))
            dest = Path(FolderTool.normalize_path(destinationPath))

            if not FolderTool.is_path_inside_folder(str(dest), str(source)) and not FolderTool.contains_junction(str(source)):
                # complete copy next to the destination, which only appears when everything is copied
                temporaryFolder = dest.parent / uuid.uuid4().hex[:8]
                temporaryFolderIsCreated = False

                try:
                    os.mkdir(temporaryFolder)
                    temporaryFolderIsCreated = True
                    shutil.copytree(source, temporaryFolder, symlinks=True, dirs_exist_ok=True)
                    os.rename(temporaryFolder, dest)
                    success = True
                except Exception:
                    success = False

                    if temporaryFolderIsCreated:
                        shutil.rmtree(temporaryFolder, ignore_errors=True)

        return success

    @staticmethod
    def move_folder(sourcePath: str, destinationPath: str):
        """
            method used for move the folder and all its content to a destination path
            (refused if the destination is already used or if it is inside the folder)
            (to an other disk: the folder is copied, then deleted only if the copy is complete;
            if this deletion fails the method return False, but the complete copy stays at the destination)

                return:
                    bool
        """
        success = False

        if FolderTool.folder_exists(sourcePath) and not FolderTool.is_folder_protected(sourcePath):
            source = Path(FolderTool.normalize_path(sourcePath))
            dest = Path(FolderTool.normalize_path(destinationPath))
            destinationIsFree = not FolderTool.path_exists(destinationPath) or FolderTool.is_case_rename(str(source), destinationPath)

            if destinationIsFree and not FolderTool.is_path_inside_folder(str(dest), str(source)):
                try:
                    os.rename(source, dest)
                    success = True
                except OSError as error:
                    # other disk: the link and the folder which contains a mounted disk are refused before the copy
                    if (error.errno == errno.EXDEV and not FolderTool.is_folder_link(str(source))
                            and not FolderTool.contains_mounted_disk(str(source))):
                        if FolderTool.copy_folder(str(source), str(dest)):
                            success = FolderTool.delete_folder(str(source), deleteContent=True)

        return success

    @staticmethod
    def delete_folder(folderPath: str, deleteContent: bool = False):
        """
            method used for delete the folder from disk
            (a folder which is not empty is refused, except if deleteContent is True: all its content is then lost)
            (a protected folder, or a folder which contains a mounted disk, is always refused)
            (if the folder is a link, only the link is deleted; the links of the content are deleted but never followed)
            (if an element can not be deleted the method return False, but the elements already deleted are lost)

                return:
                    bool
        """
        success = False

        if (FolderTool.folder_exists(folderPath)
                and FolderTool.check_attribute_type_conformity(deleteContent, bool)
                and not FolderTool.is_folder_protected(folderPath)):
            path = FolderTool.normalize_path(folderPath)

            try:
                if FolderTool.is_folder_link(path):
                    os.unlink(path)
                    success = True

                elif FolderTool.is_folder_empty(path):
                    os.rmdir(path)
                    success = True

                elif deleteContent and not FolderTool.contains_mounted_disk(path):
                    shutil.rmtree(path, onexc=FolderTool.retry_read_only_deletion)
                    success = True
            except Exception:
                success = False

        return success

    """manipulation protection methods"""
    @staticmethod
    def contains_junction(folderPath: str):
        """
            method used for know if a subfolder is a Windows junction, at any level
            (the copy would open the junction and could never end)

                return:
                    bool
        """
        junctionFound = False
        subfolders = FolderTool.get_folder_subfolders(folderPath, recursive=True)

        if subfolders != False:
            for subfolder in subfolders:
                if FolderTool.is_folder_junction(subfolder):
                    junctionFound = True

        return junctionFound

    @staticmethod
    def contains_mounted_disk(folderPath: str):
        """
            method used for know if a disk is mounted in a subfolder, at any level
            (the deletion of the folder would erase the content of this disk)

                return:
                    bool
        """
        mountedDiskFound = False
        subfolders = FolderTool.get_folder_subfolders(folderPath, recursive=True)

        if subfolders != False:
            for subfolder in subfolders:
                if not FolderTool.is_folder_link(subfolder) and FolderTool.is_folder_root(subfolder):
                    mountedDiskFound = True

        return mountedDiskFound

    @staticmethod
    def retry_read_only_deletion(deleteFunction, path: str, error: Exception):
        """
            method used by delete_folder for retry the deletion of an element refused by Windows because it is read-only
            (Linux and macOS already delete these elements; all the other failures are raised again and stop the deletion)

                return:
                    None
        """
        # st_file_attributes exists only on Windows
        fileAttributes = getattr(os.lstat(path), "st_file_attributes", 0)

        if (deleteFunction in (os.unlink, os.rmdir) and fileAttributes & stat.FILE_ATTRIBUTE_READONLY
                and not FolderTool.is_folder_link(path)):
            os.chmod(path, stat.S_IWRITE)
            deleteFunction(path)
        else:
            raise error