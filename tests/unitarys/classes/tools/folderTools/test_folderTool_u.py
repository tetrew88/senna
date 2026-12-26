"""extra import"""
import errno
import json
import os
import shutil
import stat
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.tools.folderTools.folderTool import *

class Test_folderTool_u(unittest.TestCase):
    """
        testing class of the FolderTool

            attribute:
                folderTool: class to test

            test list:
                class conformity
                creation

                methods:
                    static methods:
                        check methods:
                            check_attribute_type_conformity

                        init methods:
                            __init_from_dict__
                            __init_from_json__
                            __init_from_bytes__

                        check methods:
                            folder_exists
                            path_exists

                        get methods:
                            normalize_path
                            get_folder_path
                            get_folder_parent_directory
                            get_folder_name
                            get_folder_permissions
                            get_folder_creation_datetime
                            get_folder_modification_datetime
                            get_folder_access_datetime
                            get_folder_metadata

                        is methods:
                            is_folder_readable
                            is_folder_writable
                            is_folder_traversable
                            is_folder_empty
                            is_folder_symlink
                            is_folder_junction
                            is_folder_link
                            is_same_folder
                            is_path_inside_folder
                            is_folder_root
                            is_folder_protected
                            is_case_rename

                        content methods:
                            read_folder_entries
                            explore_folder
                            get_folder_files
                            get_folder_subfolders
                            analyze_folder
                            get_folder_size
                            get_folder_file_count
                            get_folder_subfolder_count

                        folder manipulation methods:
                            create_folder
                            rename_folder
                            copy_folder
                            move_folder
                            delete_folder

                        manipulation protection methods:
                            contains_junction
                            contains_mounted_disk
                            retry_read_only_deletion

                failure cases:
                    folder access failure
                    folder manipulation failure

                portability cases:
                    links (simulated: Windows refuses their creation without specific rights)
                    case rename
                    other disk
                    read-only elements of Windows
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.folderTool = FolderTool(
            id=1,
            toolId=10,
            toolType="folderTool",
            toolName="FolderTool",
            toolVersion="1.0.0",
            toolConfig={"includeContent": False},
            readOnly=False,
            classType="FolderTool",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FolderTool",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["folderToolTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FolderTool.get_folder_path(self.tempDir.name)
        self.projectFolder = str(Path(self.directory) / "project")
        self.subfolder = str(Path(self.projectFolder) / "sources")
        self.deepFolder = str(Path(self.subfolder) / "deep")
        self.missingFolder = str(Path(self.directory) / "missing")

        # project: readme.txt (5 bytes), sources/main.py (3 bytes), sources/deep/data.bin (2 bytes)
        Path(self.deepFolder).mkdir(parents=True)
        (Path(self.projectFolder) / "readme.txt").write_bytes(b"hello")
        (Path(self.subfolder) / "main.py").write_bytes(b"abc")
        (Path(self.deepFolder) / "data.bin").write_bytes(b"ok")

    def tearDown(self):
        self.tempDir.cleanup()

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.folderTool, FolderTool)
        assert isinstance(self.folderTool, Tool)
        assert isinstance(self.folderTool, MainClass)

        assert self.folderTool.toolType == "folderTool"
        assert self.folderTool.toolName == "FolderTool"
        assert self.folderTool.classType == "FolderTool"
        assert self.folderTool.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultTool = FolderTool(readOnly=False)
        assert defaultTool.toolId == 1
        assert defaultTool.toolType == "folderTool"
        assert defaultTool.toolName == "FolderTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            FolderTool(toolId="bad_int")

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.folderTool.to_dict()
        createdTool = FolderTool.__init_from_dict__(validDict)

        assert isinstance(createdTool, FolderTool)
        assert isinstance(createdTool, Tool)
        assert createdTool.uuid == self.folderTool.uuid
        assert createdTool.isConform == True

        with self.assertRaises(TypeError):
            FolderTool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FolderTool.__init_from_dict__({"toolId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdTool = FolderTool.__init_from_json__(self.folderTool.to_json())
        assert isinstance(createdTool, FolderTool)
        assert createdTool.uuid == self.folderTool.uuid
        with self.assertRaises(TypeError):
            FolderTool.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdTool = FolderTool.__init_from_bytes__(self.folderTool.to_bytes())
        assert isinstance(createdTool, FolderTool)
        assert createdTool.uuid == self.folderTool.uuid
        with self.assertRaises(TypeError):
            FolderTool.__init_from_bytes__(False)

    def test_folder_exists_and_path_exists(self):
        filePath = str(Path(self.projectFolder) / "readme.txt")
        assert FolderTool.folder_exists(self.projectFolder) == True
        assert FolderTool.folder_exists(self.missingFolder) == False
        assert FolderTool.folder_exists(filePath) == False
        assert FolderTool.folder_exists("") == False
        assert FolderTool.folder_exists(123) == False

        assert FolderTool.path_exists(self.projectFolder) == True
        assert FolderTool.path_exists(filePath) == True
        assert FolderTool.path_exists(self.missingFolder) == False

        # a path which can not be checked is considered as used
        assert FolderTool.path_exists("") == True
        assert FolderTool.path_exists(123) == True
        with (mock.patch.object(FolderTool, "normalize_path", side_effect=lambda path: path),
              mock.patch.object(os, "lstat", side_effect=PermissionError("denied"))):
            assert FolderTool.path_exists(self.missingFolder) == True

    def test_normalize_path(self):
        assert FolderTool.normalize_path(self.projectFolder) == self.projectFolder
        assert FolderTool.normalize_path(self.projectFolder + "/") == self.projectFolder
        assert FolderTool.normalize_path(str(Path(self.projectFolder) / "sources" / ".." / "other")) == str(Path(self.projectFolder) / "other")
        assert FolderTool.normalize_path(str(Path(self.projectFolder) / "sources" / "..")) == self.projectFolder
        assert FolderTool.normalize_path(Path(self.directory).anchor) == Path(self.directory).anchor
        assert FolderTool.normalize_path("project") == str(Path(os.getcwd()).resolve() / "project")
        assert FolderTool.normalize_path("") == ""
        assert FolderTool.normalize_path("   ") == ""
        assert FolderTool.normalize_path(123) == ""

        # the user directory is replaced, a name which only starts with "~" is kept
        with mock.patch.dict(os.environ, {"HOME": self.directory, "USERPROFILE": self.directory}):
            assert FolderTool.normalize_path("~") == self.directory
            assert FolderTool.normalize_path("~/project") == self.projectFolder
            assert FolderTool.normalize_path("~archive") == str(Path(os.getcwd()).resolve() / "~archive")

        with mock.patch.object(Path, "resolve", side_effect=OSError("disk failure")):
            assert FolderTool.normalize_path(self.projectFolder) == ""

    def test_folder_get_methods(self):
        assert FolderTool.get_folder_path(self.projectFolder) == self.projectFolder
        assert FolderTool.get_folder_path("") == ""
        assert FolderTool.get_folder_parent_directory(self.projectFolder) == self.directory
        assert FolderTool.get_folder_parent_directory("") == ""
        assert FolderTool.get_folder_name(self.projectFolder) == "project"
        assert FolderTool.get_folder_name(Path(self.directory).anchor) == ""
        assert FolderTool.get_folder_name("") == ""

        assert FolderTool.get_folder_permissions(self.projectFolder).startswith("0o")
        assert isinstance(FolderTool.get_folder_creation_datetime(self.projectFolder), datetime)
        assert isinstance(FolderTool.get_folder_modification_datetime(self.projectFolder), datetime)
        assert isinstance(FolderTool.get_folder_access_datetime(self.projectFolder), datetime)

        # the datetimes are in UTC
        for method in [FolderTool.get_folder_creation_datetime, FolderTool.get_folder_modification_datetime, FolderTool.get_folder_access_datetime]:
            assert method(self.projectFolder).utcoffset() == timedelta(0)

        os.utime(self.projectFolder, (1_700_000_000, 1_700_000_060))
        assert FolderTool.get_folder_modification_datetime(self.projectFolder).isoformat() == "2023-11-14T22:14:20+00:00"

        assert FolderTool.get_folder_permissions(self.missingFolder) == ""
        assert FolderTool.get_folder_creation_datetime(self.missingFolder) is None
        assert FolderTool.get_folder_modification_datetime(self.missingFolder) is None
        assert FolderTool.get_folder_access_datetime(self.missingFolder) is None

    def test_get_folder_metadata(self):
        metadata = FolderTool.get_folder_metadata(self.projectFolder)
        assert metadata["folderName"] == "project"
        assert metadata["folderPath"] == self.projectFolder
        assert metadata["parentDirectory"] == self.directory
        assert metadata["isReadable"] == True
        assert metadata["isLink"] == False
        assert metadata["isEmpty"] == False
        assert metadata["creationDatetimeIsoFormat"] == metadata["creationDatetime"].isoformat()

        # the content is read only if it is asked
        assert "size" not in metadata
        with mock.patch.object(FolderTool, "explore_folder") as explore:
            FolderTool.get_folder_metadata(self.projectFolder)
            assert explore.called == False

        metadata = FolderTool.get_folder_metadata(self.projectFolder, includeContent=True)
        assert metadata["size"] == 10
        assert metadata["fileCount"] == 3
        assert metadata["subfolderCount"] == 2
        assert metadata["contentIsComplete"] == True

        assert FolderTool.get_folder_metadata(self.missingFolder) == {}
        assert FolderTool.get_folder_metadata(self.projectFolder, includeContent="bad") == {}

    def test_folder_is_methods(self):
        assert FolderTool.is_folder_readable(self.projectFolder) == True
        assert FolderTool.is_folder_writable(self.projectFolder) == True
        assert FolderTool.is_folder_traversable(self.projectFolder) == True
        assert FolderTool.is_folder_empty(self.projectFolder) == False
        assert FolderTool.is_folder_symlink(self.projectFolder) == False
        assert FolderTool.is_folder_junction(self.projectFolder) == False
        assert FolderTool.is_folder_link(self.projectFolder) == False

        for isMethod in [FolderTool.is_folder_readable, FolderTool.is_folder_writable, FolderTool.is_folder_traversable,
                         FolderTool.is_folder_empty, FolderTool.is_folder_symlink, FolderTool.is_folder_junction, FolderTool.is_folder_link]:
            assert isMethod(self.missingFolder) == False
            assert isMethod("") == False
            assert isMethod(123) == False

        emptyFolder = str(Path(self.directory) / "empty")
        assert FolderTool.create_folder(emptyFolder) == True
        assert FolderTool.is_folder_empty(emptyFolder) == True

    def test_folder_links(self):
        with mock.patch.object(Path, "is_symlink", return_value=True):
            assert FolderTool.is_folder_symlink(self.projectFolder) == True
            assert FolderTool.is_folder_link(self.projectFolder) == True

        with (mock.patch.object(FolderTool, "normalize_path", side_effect=lambda path: path),
              mock.patch.object(os, "lstat", return_value=mock.Mock(st_reparse_tag=WINDOWS_JUNCTION_TAG))):
            assert FolderTool.is_folder_junction(self.projectFolder) == True

        with mock.patch.object(FolderTool, "is_folder_junction", return_value=True):
            assert FolderTool.is_folder_link(self.projectFolder) == True

    def test_is_same_folder_and_is_path_inside_folder(self):
        assert FolderTool.is_same_folder(self.projectFolder, self.projectFolder) == True
        assert FolderTool.is_same_folder(self.projectFolder, self.subfolder) == False
        assert FolderTool.is_same_folder(self.projectFolder, self.missingFolder) == False
        with mock.patch.object(os.path, "samefile", side_effect=PermissionError("denied")):
            assert FolderTool.is_same_folder(self.projectFolder, self.projectFolder) == False

        assert FolderTool.is_path_inside_folder(self.deepFolder, self.projectFolder) == True
        assert FolderTool.is_path_inside_folder(str(Path(self.projectFolder) / "new" / "new"), self.projectFolder) == True
        assert FolderTool.is_path_inside_folder(self.projectFolder, self.projectFolder) == False
        assert FolderTool.is_path_inside_folder(self.projectFolder + "2", self.projectFolder) == False
        assert FolderTool.is_path_inside_folder(self.deepFolder, self.missingFolder) == False
        assert FolderTool.is_path_inside_folder("", self.projectFolder) == False

    def test_is_folder_root(self):
        assert FolderTool.is_folder_root(Path(self.directory).anchor) == True
        assert FolderTool.is_folder_root(self.projectFolder) == False
        assert FolderTool.is_folder_root("") == False

        with mock.patch.object(os.path, "ismount", return_value=True):
            assert FolderTool.is_folder_root(self.projectFolder) == True
        with mock.patch.object(os.path, "ismount", side_effect=PermissionError("denied")):
            assert FolderTool.is_folder_root(self.projectFolder) == False

    def test_is_folder_protected(self):
        assert FolderTool.is_folder_protected(Path(self.directory).anchor) == True
        assert FolderTool.is_folder_protected(str(Path.home())) == True
        assert FolderTool.is_folder_protected(self.projectFolder) == False

        with mock.patch.object(Path, "home", return_value=Path(self.subfolder)):
            assert FolderTool.is_folder_protected(self.projectFolder) == True
            assert FolderTool.is_folder_protected(self.subfolder) == True
            assert FolderTool.is_folder_protected(self.deepFolder) == False

        # user directory not found: all the folders are protected
        with mock.patch.object(Path, "home", return_value=Path(self.missingFolder)):
            assert FolderTool.is_folder_protected(self.projectFolder) == True
        with mock.patch.object(Path, "home", side_effect=RuntimeError("no user directory")):
            assert FolderTool.is_folder_protected(self.projectFolder) == True

    def test_read_folder_entries_and_explore_folder(self):
        entries = FolderTool.read_folder_entries(self.projectFolder)
        assert entries == {"files": [str(Path(self.projectFolder) / "readme.txt")], "subfolders": [self.subfolder]}
        assert FolderTool.read_folder_entries(self.missingFolder) == False

        content = FolderTool.explore_folder(self.projectFolder)
        assert len(content["files"]) == 3
        assert sorted(content["subfolders"]) == [self.subfolder, self.deepFolder]
        assert content["isComplete"] == True
        assert FolderTool.explore_folder(self.missingFolder) == False

        # a link is listed, but never opened
        with mock.patch.object(FolderTool, "is_folder_link", side_effect=lambda path: path == self.subfolder):
            content = FolderTool.explore_folder(self.projectFolder)
            assert content["subfolders"] == [self.subfolder]
            assert len(content["files"]) == 1
            assert content["isComplete"] == True

    def test_get_folder_files_and_subfolders(self):
        readmePath = str(Path(self.projectFolder) / "readme.txt")
        assert FolderTool.get_folder_files(self.projectFolder) == [readmePath]
        assert FolderTool.get_folder_files(self.projectFolder, recursive=True) == sorted([
            readmePath, str(Path(self.subfolder) / "main.py"), str(Path(self.deepFolder) / "data.bin")])
        assert FolderTool.get_folder_subfolders(self.projectFolder) == [self.subfolder]
        assert FolderTool.get_folder_subfolders(self.projectFolder, recursive=True) == [self.subfolder, self.deepFolder]

        for getMethod in [FolderTool.get_folder_files, FolderTool.get_folder_subfolders]:
            assert getMethod(self.missingFolder) == False
            assert getMethod(self.missingFolder, recursive=True) == False
            assert getMethod(self.projectFolder, recursive="bad") == False

    def test_analyze_folder(self):
        assert FolderTool.analyze_folder(self.projectFolder) == {"size": 10, "fileCount": 3, "subfolderCount": 2, "contentIsComplete": True}
        assert FolderTool.analyze_folder(self.missingFolder) == {"size": -1, "fileCount": -1, "subfolderCount": -1, "contentIsComplete": False}

        assert FolderTool.get_folder_size(self.projectFolder) == 10
        assert FolderTool.get_folder_file_count(self.projectFolder) == 3
        assert FolderTool.get_folder_subfolder_count(self.projectFolder) == 2
        assert FolderTool.get_folder_size(self.missingFolder) == -1

        # forbidden subfolder: the values are a minimum
        realListdir = os.listdir

        def forbidden_listdir(path):
            if str(path) == self.deepFolder:
                raise PermissionError("denied")
            return realListdir(path)

        with mock.patch.object(os, "listdir", side_effect=forbidden_listdir):
            assert FolderTool.analyze_folder(self.projectFolder) == {"size": 8, "fileCount": 2, "subfolderCount": 2, "contentIsComplete": False}

        # file removed during the analysis
        with mock.patch.object(FolderTool, "explore_folder", return_value={"files": [self.missingFolder], "subfolders": [], "isComplete": True}):
            assert FolderTool.analyze_folder(self.projectFolder) == {"size": 0, "fileCount": 1, "subfolderCount": 0, "contentIsComplete": False}

    def test_create_folder(self):
        newFolder = str(Path(self.directory) / "new" / "folder")
        assert FolderTool.create_folder(newFolder) == False
        assert FolderTool.create_folder(newFolder, createParents=True) == True
        assert FolderTool.folder_exists(newFolder) == True

        assert FolderTool.create_folder(newFolder) == False
        assert FolderTool.create_folder(newFolder, createParents=True) == False
        assert FolderTool.create_folder("") == False
        assert FolderTool.create_folder(self.missingFolder, createParents="bad") == False

    def test_rename_folder(self):
        otherFolder = str(Path(self.directory) / "other")
        assert FolderTool.create_folder(otherFolder) == True

        for badName in ["sub/bad", "sub\\bad", "C:bad", ".", "..", "", "   ", 123]:
            assert FolderTool.rename_folder(self.projectFolder, badName) == False
        assert FolderTool.rename_folder(self.projectFolder, "other") == False
        assert FolderTool.rename_folder(self.projectFolder, "project") == False
        assert FolderTool.rename_folder(self.missingFolder, "new") == False

        assert FolderTool.rename_folder(self.projectFolder, "renamed") == True
        assert sorted(os.listdir(self.directory)) == ["other", "renamed"]
        assert FolderTool.get_folder_file_count(str(Path(self.directory) / "renamed")) == 3

    def test_copy_folder(self):
        copiedFolder = str(Path(self.directory) / "copied")
        assert FolderTool.copy_folder(self.projectFolder, copiedFolder) == True
        assert FolderTool.analyze_folder(copiedFolder) == FolderTool.analyze_folder(self.projectFolder)
        assert (Path(copiedFolder) / "sources" / "deep" / "data.bin").read_bytes() == b"ok"

        assert FolderTool.copy_folder(self.projectFolder, copiedFolder) == False
        assert FolderTool.copy_folder(self.missingFolder, str(Path(self.directory) / "new")) == False
        assert FolderTool.copy_folder(self.projectFolder, "") == False
        assert FolderTool.copy_folder(self.projectFolder, str(Path(self.missingFolder) / "new")) == False
        assert sorted(os.listdir(self.directory)) == ["copied", "project"]

    def test_move_folder(self):
        movedFolder = str(Path(self.directory) / "moved")
        assert FolderTool.move_folder(self.projectFolder, movedFolder) == True
        assert os.listdir(self.directory) == ["moved"]
        assert FolderTool.get_folder_file_count(movedFolder) == 3

        assert FolderTool.move_folder(movedFolder, movedFolder) == False
        assert FolderTool.move_folder(self.missingFolder, movedFolder) == False
        assert FolderTool.move_folder(movedFolder, "") == False
        assert FolderTool.move_folder(movedFolder, str(Path(self.missingFolder) / "new")) == False
        assert os.listdir(self.directory) == ["moved"]

    def test_delete_folder(self):
        assert FolderTool.delete_folder(self.projectFolder) == False
        assert FolderTool.delete_folder(self.projectFolder, deleteContent="bad") == False
        assert FolderTool.delete_folder(self.missingFolder) == False
        assert FolderTool.get_folder_file_count(self.projectFolder) == 3

        assert FolderTool.delete_folder(self.projectFolder, deleteContent=True) == True
        assert os.listdir(self.directory) == []

        assert FolderTool.create_folder(self.projectFolder) == True
        assert FolderTool.delete_folder(self.projectFolder) == True
        assert os.listdir(self.directory) == []

    def test_delete_folder_link(self):
        # only the link is deleted, its content is never touched
        with (mock.patch.object(FolderTool, "is_folder_link", return_value=True),
              mock.patch.object(os, "unlink") as unlink, mock.patch.object(shutil, "rmtree") as rmtree):
            assert FolderTool.delete_folder(self.projectFolder, deleteContent=True) == True
            unlink.assert_called_once_with(self.projectFolder)
            assert rmtree.called == False

    def test_contains_junction_and_contains_mounted_disk(self):
        assert FolderTool.contains_junction(self.projectFolder) == False
        assert FolderTool.contains_mounted_disk(self.projectFolder) == False
        assert FolderTool.contains_junction(self.missingFolder) == False
        assert FolderTool.contains_mounted_disk(self.missingFolder) == False

        with mock.patch.object(FolderTool, "is_folder_junction", side_effect=lambda path: path == self.subfolder):
            assert FolderTool.contains_junction(self.projectFolder) == True
            assert FolderTool.copy_folder(self.projectFolder, self.missingFolder) == False

        with mock.patch.object(os.path, "ismount", side_effect=lambda path: path == self.deepFolder):
            assert FolderTool.contains_mounted_disk(self.projectFolder) == True
            assert FolderTool.delete_folder(self.projectFolder, deleteContent=True) == False
        assert FolderTool.get_folder_file_count(self.projectFolder) == 3

    def test_retry_read_only_deletion(self):
        readmePath = str(Path(self.projectFolder) / "readme.txt")
        error = PermissionError("denied")
        readOnlyStats = mock.Mock(st_file_attributes=stat.FILE_ATTRIBUTE_READONLY, st_reparse_tag=0)

        # element without the read-only attribute of Windows: the failure stops the deletion
        with self.assertRaises(PermissionError):
            FolderTool.retry_read_only_deletion(os.unlink, readmePath, error)
        assert Path(readmePath).exists() == True

        with mock.patch.object(os, "lstat", return_value=readOnlyStats):
            # other operation than a deletion
            with self.assertRaises(PermissionError):
                FolderTool.retry_read_only_deletion(os.listdir, readmePath, error)

            # link: the rights of its target are never changed
            with mock.patch.object(FolderTool, "is_folder_link", return_value=True):
                with self.assertRaises(PermissionError):
                    FolderTool.retry_read_only_deletion(os.unlink, readmePath, error)

            with mock.patch.object(FolderTool, "is_folder_link", return_value=False):
                FolderTool.retry_read_only_deletion(os.unlink, readmePath, error)
        assert Path(readmePath).exists() == False

    def test_folder_access_failure(self):
        with mock.patch.object(Path, "is_dir", side_effect=PermissionError("denied")):
            assert FolderTool.folder_exists(self.projectFolder) == False
        with mock.patch.object(Path, "is_symlink", side_effect=PermissionError("denied")):
            assert FolderTool.is_folder_symlink(self.projectFolder) == False
        with mock.patch.object(FolderTool, "normalize_path", return_value=self.projectFolder):
            with mock.patch.object(Path, "resolve", side_effect=OSError("disk failure")):
                assert FolderTool.get_folder_path(self.projectFolder) == ""

        # folder removed between the existence check and the access
        with mock.patch.object(FolderTool, "folder_exists", return_value=True):
            assert FolderTool.get_folder_permissions(self.missingFolder) == ""
            assert FolderTool.get_folder_creation_datetime(self.missingFolder) is None
            assert FolderTool.get_folder_modification_datetime(self.missingFolder) is None
            assert FolderTool.get_folder_access_datetime(self.missingFolder) is None
            assert FolderTool.get_folder_metadata(self.missingFolder) == {}
            assert FolderTool.is_folder_readable(self.missingFolder) == False
            assert FolderTool.is_folder_empty(self.missingFolder) == False
            assert FolderTool.read_folder_entries(self.missingFolder) == False

    def test_folder_manipulation_failure(self):
        with mock.patch.object(os, "rename", side_effect=PermissionError("denied")):
            assert FolderTool.rename_folder(self.projectFolder, "renamed") == False
            assert FolderTool.move_folder(self.projectFolder, self.missingFolder) == False
            assert FolderTool.copy_folder(self.projectFolder, self.missingFolder) == False
        with mock.patch.object(shutil, "copytree", side_effect=OSError("disk full")):
            assert FolderTool.copy_folder(self.projectFolder, self.missingFolder) == False
        with mock.patch.object(shutil, "rmtree", side_effect=PermissionError("denied")):
            assert FolderTool.delete_folder(self.projectFolder, deleteContent=True) == False

        # the original is intact, and the incomplete copies are deleted
        assert os.listdir(self.directory) == ["project"]
        assert FolderTool.get_folder_file_count(self.projectFolder) == 3

    def test_is_case_rename(self):
        upperFolder = str(Path(self.directory) / "PROJECT")
        assert FolderTool.is_case_rename(self.projectFolder, self.projectFolder) == False
        assert FolderTool.is_case_rename(self.projectFolder, self.subfolder) == False
        assert FolderTool.is_case_rename(123, upperFolder) == False

        # same behaviour on all systems, case sensitive or not
        with mock.patch.object(FolderTool, "is_same_folder", return_value=True):
            assert FolderTool.is_case_rename(self.projectFolder, upperFolder) == True
            assert FolderTool.is_case_rename(self.projectFolder, self.missingFolder) == False

    def test_folder_case_rename(self):
        upperFolder = str(Path(self.directory) / "PROJECT")
        assert FolderTool.rename_folder(self.projectFolder, "PROJECT") == True
        assert os.listdir(self.directory) == ["PROJECT"]

        assert FolderTool.move_folder(upperFolder, self.projectFolder) == True
        assert os.listdir(self.directory) == ["project"]
        assert FolderTool.get_folder_file_count(self.projectFolder) == 3

    def test_move_folder_other_disk(self):
        movedFolder = str(Path(self.directory) / "moved")
        realRename = os.rename

        def other_disk_rename(source, destination):
            if str(source) == self.projectFolder:
                raise OSError(errno.EXDEV, "other disk")
            realRename(source, destination)

        with mock.patch.object(os, "rename", side_effect=other_disk_rename):
            # failure during the copy: the original is intact
            with mock.patch.object(shutil, "copytree", side_effect=OSError("disk full")):
                assert FolderTool.move_folder(self.projectFolder, movedFolder) == False
            assert os.listdir(self.directory) == ["project"]

            # link and mounted disk: refused before the copy
            with mock.patch.object(FolderTool, "is_folder_link", return_value=True):
                assert FolderTool.move_folder(self.projectFolder, movedFolder) == False
            with mock.patch.object(FolderTool, "contains_mounted_disk", return_value=True):
                assert FolderTool.move_folder(self.projectFolder, movedFolder) == False
            assert os.listdir(self.directory) == ["project"]

            assert FolderTool.move_folder(self.projectFolder, movedFolder) == True

        assert os.listdir(self.directory) == ["moved"]
        assert FolderTool.get_folder_file_count(movedFolder) == 3