"""extra import"""
import errno
import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.fileTool import *

class Test_fileTool_u(unittest.TestCase):
    """
        testing class of the FileTool

            attribute:
                fileTool: class to test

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
                            file_exists

                        get methods:
                            get_file_path
                            get_file_directory
                            get_file_name
                            get_file_extension
                            get_file_size
                            get_file_permissions
                            get_file_creation_datetime
                            get_file_modification_datetime
                            get_file_access_datetime
                            get_file_checksum
                            get_file_metadata

                        is methods:
                            is_file_readable
                            is_file_writable
                            is_file_executable
                            is_file_symlink
                            is_case_rename

                        read methods:
                            read_file

                        write methods:
                            write_file
                            append_file

                        file manipulation methods:
                            rename_file
                            copy_file
                            move_file
                            delete_file

                failure cases:
                    file access failure
                    file io failure
                    file manipulation failure

                portability cases:
                    line endings
                    same file
                    case rename
                    other disk
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.fileTool = FileTool(
            id=1,
            toolId=10,
            toolType="fileTool",
            toolName="FileTool",
            toolVersion="1.0.0",
            toolConfig={"encoding": "utf-8"},
            readOnly=False,
            classType="FileTool",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="FileTool",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["fileToolTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )
        self.tempDir = tempfile.TemporaryDirectory()
        self.sampleFile = str(Path(self.tempDir.name) / "sample.txt")

    def tearDown(self):
        self.tempDir.cleanup()

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.fileTool, FileTool)
        assert isinstance(self.fileTool, Tool)
        assert isinstance(self.fileTool, MainClass)

        assert self.fileTool.toolType == "fileTool"
        assert self.fileTool.toolName == "FileTool"
        assert self.fileTool.classType == "FileTool"
        assert self.fileTool.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultTool = FileTool(readOnly=False)
        assert defaultTool.toolId == 1
        assert defaultTool.toolType == "fileTool"
        assert defaultTool.toolName == "FileTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            FileTool(toolId="bad_int")

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.fileTool.to_dict()
        createdTool = FileTool.__init_from_dict__(validDict)

        assert isinstance(createdTool, FileTool)
        assert isinstance(createdTool, Tool)
        assert createdTool.uuid == self.fileTool.uuid
        assert createdTool.isConform == True

        with self.assertRaises(TypeError):
            FileTool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            FileTool.__init_from_dict__({"toolId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdTool = FileTool.__init_from_json__(self.fileTool.to_json())
        assert isinstance(createdTool, FileTool)
        assert createdTool.uuid == self.fileTool.uuid
        with self.assertRaises(TypeError):
            FileTool.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdTool = FileTool.__init_from_bytes__(self.fileTool.to_bytes())
        assert isinstance(createdTool, FileTool)
        assert createdTool.uuid == self.fileTool.uuid
        with self.assertRaises(TypeError):
            FileTool.__init_from_bytes__(False)
            
    def test_file_individual_metadata_methods(self):
        assert FileTool.file_exists(self.sampleFile) == False
        assert FileTool.file_exists("") == False
        assert FileTool.file_exists(123) == False

        assert FileTool.get_file_path(self.sampleFile) == str(Path(self.sampleFile).resolve(strict=False))
        assert FileTool.get_file_path("") == ""
        assert FileTool.get_file_directory(self.sampleFile) == str(Path(self.tempDir.name).resolve(strict=False))
        assert FileTool.get_file_directory("") == ""
        assert FileTool.get_file_name(self.sampleFile, True) == "sample.txt"
        assert FileTool.get_file_name(self.sampleFile, False) == "sample"
        assert FileTool.get_file_extension(self.sampleFile) == ".txt"
        assert FileTool.get_file_size(self.sampleFile) == -1
        assert FileTool.get_file_permissions(self.sampleFile) == ""
        assert FileTool.is_file_readable(self.sampleFile) == False
        assert FileTool.is_file_writable(self.sampleFile) == False
        assert FileTool.is_file_executable(self.sampleFile) == False
        assert FileTool.is_file_symlink(self.sampleFile) == False
        assert FileTool.get_file_creation_datetime(self.sampleFile) is None
        assert FileTool.get_file_modification_datetime(self.sampleFile) is None
        assert FileTool.get_file_access_datetime(self.sampleFile) is None
        assert FileTool.get_file_checksum(self.sampleFile) == ""
        assert FileTool.get_file_metadata(self.sampleFile) == {}

        assert FileTool.write_file(self.sampleFile, "hello senna") == True
        assert FileTool.file_exists(self.sampleFile) == True
        assert FileTool.get_file_size(self.sampleFile) == 11
        assert FileTool.get_file_permissions(self.sampleFile).startswith("0o")
        assert FileTool.is_file_readable(self.sampleFile) == True
        assert FileTool.is_file_writable(self.sampleFile) == True
        assert isinstance(FileTool.is_file_executable(self.sampleFile), bool)
        assert FileTool.is_file_symlink(self.sampleFile) == False
        assert isinstance(FileTool.get_file_creation_datetime(self.sampleFile), datetime)
        assert isinstance(FileTool.get_file_modification_datetime(self.sampleFile), datetime)
        assert isinstance(FileTool.get_file_access_datetime(self.sampleFile), datetime)

        # the datetimes are in UTC
        for method in [FileTool.get_file_creation_datetime, FileTool.get_file_modification_datetime, FileTool.get_file_access_datetime]:
            assert method(self.sampleFile).utcoffset() == timedelta(0)

        os.utime(self.sampleFile, (1_700_000_000, 1_700_000_060))
        assert FileTool.get_file_modification_datetime(self.sampleFile).isoformat() == "2023-11-14T22:14:20+00:00"
        assert len(FileTool.get_file_checksum(self.sampleFile)) == 64

        meta = FileTool.get_file_metadata(self.sampleFile, includeChecksum=True)
        assert meta["fileName"] == "sample.txt"
        assert meta["baseName"] == "sample"
        assert meta["extension"] == ".txt"
        assert meta["directoryPath"] == FileTool.get_file_directory(self.sampleFile)
        assert meta["size"] == 11
        assert "checksum" in meta

    def test_file_io_and_manipulation_methods(self):
        assert FileTool.write_file(self.sampleFile, "line1") == True
        assert FileTool.write_file(self.sampleFile, "blocked", overwrite=False) == False
        assert FileTool.read_file(self.sampleFile) == "line1"

        assert FileTool.append_file(self.sampleFile, "\nline2") == True
        assert FileTool.read_file(self.sampleFile) == "line1\nline2"

        # Rename
        assert FileTool.rename_file(self.sampleFile, "sub/bad.txt") == False
        assert FileTool.rename_file(self.sampleFile, "sub\\bad.txt") == False
        assert FileTool.rename_file(self.sampleFile, "..") == False
        assert FileTool.rename_file(self.sampleFile, "renamed.txt") == True
        renamedFile = str(Path(self.tempDir.name) / "renamed.txt")
        assert FileTool.file_exists(self.sampleFile) == False
        assert FileTool.file_exists(renamedFile) == True

        # Copy
        copiedFile = str(Path(self.tempDir.name) / "copied.txt")
        assert FileTool.copy_file(renamedFile, copiedFile) == True
        assert FileTool.copy_file(renamedFile, copiedFile, overwrite=False) == False
        assert FileTool.copy_file(renamedFile, copiedFile, overwrite=True) == True

        # Move
        movedFile = str(Path(self.tempDir.name) / "moved.txt")
        assert FileTool.move_file(copiedFile, movedFile) == True
        assert FileTool.file_exists(copiedFile) == False
        assert FileTool.file_exists(movedFile) == True
        assert FileTool.move_file(renamedFile, movedFile, overwrite=False) == False
        assert FileTool.move_file(renamedFile, movedFile, overwrite=True) == True

        # Delete
        assert FileTool.delete_file(movedFile) == True
        assert FileTool.file_exists(movedFile) == False
        assert FileTool.delete_file(movedFile) == False

    def test_rename_file_overwrite(self):
        existingFile = str(Path(self.tempDir.name) / "existing.txt")
        assert FileTool.write_file(self.sampleFile, "new") == True
        assert FileTool.write_file(existingFile, "old") == True

        assert FileTool.rename_file(self.sampleFile, "existing.txt") == False
        assert FileTool.read_file(self.sampleFile) == "new"
        assert FileTool.read_file(existingFile) == "old"

        assert FileTool.rename_file(self.sampleFile, "existing.txt", overwrite=True) == True
        assert FileTool.file_exists(self.sampleFile) == False
        assert FileTool.read_file(existingFile) == "new"

    def test_file_access_failure(self):
        with mock.patch.object(Path, "is_file", side_effect=PermissionError("denied")):
            assert FileTool.file_exists(self.sampleFile) == False

        with mock.patch.object(Path, "is_symlink", side_effect=PermissionError("denied")):
            assert FileTool.is_file_symlink(self.sampleFile) == False

        # File removed between the existence check and the access
        with mock.patch.object(FileTool, "file_exists", return_value=True):
            assert FileTool.get_file_size(self.sampleFile) == -1
            assert FileTool.get_file_permissions(self.sampleFile) == ""
            assert FileTool.get_file_creation_datetime(self.sampleFile) is None
            assert FileTool.get_file_modification_datetime(self.sampleFile) is None
            assert FileTool.get_file_access_datetime(self.sampleFile) is None
            assert FileTool.get_file_checksum(self.sampleFile) == ""
            assert FileTool.get_file_metadata(self.sampleFile) == {}

    def test_file_io_failure(self):
        missingDirectoryFile = str(Path(self.tempDir.name) / "missing" / "sample.txt")
        assert FileTool.write_file(missingDirectoryFile, "content") == False
        assert FileTool.file_exists(missingDirectoryFile) == False

        assert FileTool.write_file(self.sampleFile, "content") == True
        assert FileTool.read_file(self.sampleFile, encoding="badEncoding") == False
        assert FileTool.append_file(self.sampleFile, "bad", encoding="badEncoding") == False
        assert FileTool.write_file(self.sampleFile, "\u00e9", encoding="ascii") == False
        assert FileTool.append_file(self.sampleFile, "\u00e9", encoding="ascii") == False
        assert FileTool.read_file(self.sampleFile) == "content"

    def test_file_manipulation_failure(self):
        missingDirectoryFile = str(Path(self.tempDir.name) / "missing" / "sample.txt")
        existingFile = str(Path(self.tempDir.name) / "existing.txt")
        assert FileTool.write_file(self.sampleFile, "content") == True
        assert FileTool.write_file(existingFile, "old") == True

        assert FileTool.copy_file(self.sampleFile, missingDirectoryFile) == False
        assert FileTool.move_file(self.sampleFile, missingDirectoryFile) == False

        with mock.patch.object(os, "replace", side_effect=PermissionError("denied")):
            assert FileTool.rename_file(self.sampleFile, "existing.txt", overwrite=True) == False
            assert FileTool.move_file(self.sampleFile, existingFile, overwrite=True) == False

        with mock.patch.object(Path, "unlink", side_effect=PermissionError("denied")):
            assert FileTool.delete_file(self.sampleFile) == False

        assert FileTool.read_file(self.sampleFile) == "content"
        assert FileTool.read_file(existingFile) == "old"

    def test_file_line_endings(self):
        for content in ("line1\nline2\n", "line1\r\nline2\r\n"):
            assert FileTool.write_file(self.sampleFile, content) == True
            assert Path(self.sampleFile).read_bytes() == content.encode("utf-8")

            assert FileTool.append_file(self.sampleFile, content) == True
            assert Path(self.sampleFile).read_bytes() == (content + content).encode("utf-8")

    def test_file_same_source_and_destination(self):
        assert FileTool.write_file(self.sampleFile, "content") == True

        for overwrite in (False, True):
            assert FileTool.rename_file(self.sampleFile, "sample.txt", overwrite=overwrite) == False
            assert FileTool.move_file(self.sampleFile, self.sampleFile, overwrite=overwrite) == False
            assert FileTool.copy_file(self.sampleFile, self.sampleFile, overwrite=overwrite) == False
            assert FileTool.read_file(self.sampleFile) == "content"

    def test_is_case_rename(self):
        upperFile = str(Path(self.tempDir.name) / "SAMPLE.txt")
        otherFile = str(Path(self.tempDir.name) / "other.txt")
        assert FileTool.is_case_rename(self.sampleFile, upperFile) == False
        assert FileTool.is_case_rename(123, upperFile) == False

        assert FileTool.write_file(self.sampleFile, "content") == True
        assert FileTool.write_file(otherFile, "content") == True
        assert FileTool.is_case_rename(self.sampleFile, self.sampleFile) == False
        assert FileTool.is_case_rename(self.sampleFile, otherFile) == False

        # Same behaviour on all systems, case sensitive or not
        with mock.patch.object(FileTool, "file_exists", return_value=True):
            with mock.patch.object(Path, "samefile", return_value=True):
                assert FileTool.is_case_rename(self.sampleFile, upperFile) == True
            with mock.patch.object(Path, "samefile", side_effect=PermissionError("denied")):
                assert FileTool.is_case_rename(self.sampleFile, upperFile) == False

    def test_file_case_rename(self):
        upperFile = str(Path(self.tempDir.name) / "SAMPLE.txt")
        assert FileTool.write_file(self.sampleFile, "content") == True

        assert FileTool.rename_file(self.sampleFile, "SAMPLE.txt") == True
        assert os.listdir(self.tempDir.name) == ["SAMPLE.txt"]

        assert FileTool.move_file(upperFile, self.sampleFile) == True
        assert os.listdir(self.tempDir.name) == ["sample.txt"]
        assert FileTool.read_file(self.sampleFile) == "content"

    def test_move_file_other_disk(self):
        existingFile = str(Path(self.tempDir.name) / "existing.txt")
        assert FileTool.write_file(self.sampleFile, "new") == True
        assert FileTool.write_file(existingFile, "old") == True
        realReplace = os.replace

        def other_disk_replace(source, destination):
            if Path(source).parent == Path(self.sampleFile).parent:
                raise OSError(errno.EXDEV, "other disk")
            realReplace(source, destination)

        with mock.patch.object(os, "replace", side_effect=other_disk_replace):
            with mock.patch.object(shutil, "copy2", side_effect=OSError("disk full")):
                assert FileTool.move_file(self.sampleFile, existingFile, overwrite=True) == False
            assert FileTool.read_file(self.sampleFile) == "new"
            assert FileTool.read_file(existingFile) == "old"

            assert FileTool.move_file(self.sampleFile, existingFile, overwrite=True) == True

        assert os.listdir(self.tempDir.name) == ["existing.txt"]
        assert FileTool.read_file(existingFile) == "new"