"""extra import"""
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.bytesFileTool import *

class Test_bytesFileTool_u(unittest.TestCase):
    """
        testing class of the BytesFileTool

            attribute:
                bytesFileTool: class to test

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

                        read methods:
                            read_bytes_file

                        write methods:
                            write_bytes_file
                            append_bytes_file

                failure cases:
                    bytes reading failure
                    bytes writing failure
                    bytes appending failure

                portability cases:
                    no conversion of the content
                    symbolic link
                    permissions
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.bytesFileTool = BytesFileTool(
            id=1,
            toolId=10,
            toolType="bytesFileTool",
            toolName="BytesFileTool",
            toolVersion="1.0.0",
            toolConfig={"chunkSize": 8192},
            readOnly=False,
            classType="BytesFileTool",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="BytesFileTool",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["bytesFileToolTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )
        self.tempDir = tempfile.TemporaryDirectory()
        self.sampleFile = str(Path(self.tempDir.name) / "sample.bin")

    def tearDown(self):
        self.tempDir.cleanup()

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.bytesFileTool, BytesFileTool)
        assert isinstance(self.bytesFileTool, FileTool)
        assert isinstance(self.bytesFileTool, Tool)
        assert isinstance(self.bytesFileTool, MainClass)

        assert self.bytesFileTool.toolType == "bytesFileTool"
        assert self.bytesFileTool.toolName == "BytesFileTool"
        assert self.bytesFileTool.classType == "BytesFileTool"
        assert self.bytesFileTool.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultTool = BytesFileTool(readOnly=False)
        assert defaultTool.toolId == 3
        assert defaultTool.toolType == "bytesFileTool"
        assert defaultTool.toolName == "BytesFileTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTool(toolId="bad_int")

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.bytesFileTool.to_dict()
        createdTool = BytesFileTool.__init_from_dict__(validDict)

        assert isinstance(createdTool, BytesFileTool)
        assert isinstance(createdTool, Tool)
        assert createdTool.uuid == self.bytesFileTool.uuid
        assert createdTool.isConform == True

        with self.assertRaises(TypeError):
            BytesFileTool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            BytesFileTool.__init_from_dict__({"toolId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdTool = BytesFileTool.__init_from_json__(self.bytesFileTool.to_json())
        assert isinstance(createdTool, BytesFileTool)
        assert createdTool.uuid == self.bytesFileTool.uuid
        with self.assertRaises(TypeError):
            BytesFileTool.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdTool = BytesFileTool.__init_from_bytes__(self.bytesFileTool.to_bytes())
        assert isinstance(createdTool, BytesFileTool)
        assert createdTool.uuid == self.bytesFileTool.uuid
        with self.assertRaises(TypeError):
            BytesFileTool.__init_from_bytes__(False)

    def test_read_and_write_bytes_file(self):
        for content in (b"content", b"", b"\x00\x01\xfe\xff", bytes(range(256))):
            assert BytesFileTool.write_bytes_file(self.sampleFile, content) == True
            readContent = BytesFileTool.read_bytes_file(self.sampleFile, defaultValue="failure")
            assert readContent == content
            assert isinstance(readContent, bytes)

        assert BytesFileTool.write_bytes_file(self.sampleFile, b"new", overwrite=False) == False
        assert BytesFileTool.read_bytes_file(self.sampleFile) == bytes(range(256))

        otherFile = str(Path(self.tempDir.name) / "other.bin")
        assert BytesFileTool.write_bytes_file(otherFile, b"other", overwrite=False) == True
        assert BytesFileTool.read_bytes_file(otherFile) == b"other"

    def test_append_bytes_file(self):
        assert BytesFileTool.write_bytes_file(self.sampleFile, b"") == True
        assert BytesFileTool.append_bytes_file(self.sampleFile, b"\x00first\n") == True
        assert BytesFileTool.append_bytes_file(self.sampleFile, b"") == True
        assert BytesFileTool.append_bytes_file(self.sampleFile, b"second\xff") == True
        assert BytesFileTool.read_bytes_file(self.sampleFile) == b"\x00first\nsecond\xff"

    def test_bytes_reading_failure(self):
        assert BytesFileTool.read_bytes_file(self.sampleFile) is False
        assert BytesFileTool.read_bytes_file(self.sampleFile, defaultValue=None) is None
        assert BytesFileTool.read_bytes_file(self.tempDir.name) is False
        assert BytesFileTool.read_bytes_file("") is False
        assert BytesFileTool.read_bytes_file(123) is False

        # An empty file is not a failure
        assert BytesFileTool.write_bytes_file(self.sampleFile, b"") == True
        assert BytesFileTool.read_bytes_file(self.sampleFile) is not False
        assert BytesFileTool.read_bytes_file(self.sampleFile) == b""

        with mock.patch.object(Path, "read_bytes", side_effect=PermissionError("denied")):
            assert BytesFileTool.read_bytes_file(self.sampleFile) is False
            assert BytesFileTool.read_bytes_file(self.sampleFile, defaultValue="failure") == "failure"

    def test_bytes_writing_failure(self):
        missingDirectoryFile = str(Path(self.tempDir.name) / "missing" / "sample.bin")
        assert BytesFileTool.write_bytes_file(missingDirectoryFile, b"new") == False
        assert BytesFileTool.write_bytes_file(self.tempDir.name, b"new") == False
        assert BytesFileTool.write_bytes_file("", b"new") == False
        assert BytesFileTool.write_bytes_file(123, b"new") == False

        assert BytesFileTool.write_bytes_file(self.sampleFile, b"old") == True

        for badContent in ("text", None, 123, [1, 2]):
            assert BytesFileTool.write_bytes_file(self.sampleFile, badContent) == False
        assert BytesFileTool.write_bytes_file(self.sampleFile, b"new", overwrite="yes") == False

        with mock.patch.object(Path, "write_bytes", side_effect=OSError("disk full")):
            assert BytesFileTool.write_bytes_file(self.sampleFile, b"new") == False
        with mock.patch.object(os, "replace", side_effect=PermissionError("denied")):
            assert BytesFileTool.write_bytes_file(self.sampleFile, b"new") == False
        with mock.patch.object(BytesFileTool, "copy_file", return_value=False):
            assert BytesFileTool.write_bytes_file(self.sampleFile, b"new") == False

        # The existing file is intact and no temporary file stays
        assert BytesFileTool.read_bytes_file(self.sampleFile) == b"old"
        assert os.listdir(self.tempDir.name) == ["sample.bin"]

    def test_bytes_appending_failure(self):
        assert BytesFileTool.append_bytes_file(self.sampleFile, b"new") == False
        assert BytesFileTool.file_exists(self.sampleFile) == False
        assert BytesFileTool.append_bytes_file(self.tempDir.name, b"new") == False
        assert BytesFileTool.append_bytes_file(123, b"new") == False

        assert BytesFileTool.write_bytes_file(self.sampleFile, b"old") == True
        for badContent in ("text", None, 123):
            assert BytesFileTool.append_bytes_file(self.sampleFile, badContent) == False

        with mock.patch.object(Path, "open", side_effect=PermissionError("denied")):
            assert BytesFileTool.append_bytes_file(self.sampleFile, b"new") == False
        assert BytesFileTool.read_bytes_file(self.sampleFile) == b"old"

        # The disk is full after a part of the content: the part is removed
        def partial_write(content):
            with open(self.sampleFile, "ab") as fileHandle:
                fileHandle.write(content[:1])
            raise OSError("disk full")

        with mock.patch.object(Path, "open") as mockedOpen:
            mockedOpen.return_value.__exit__.return_value = False
            mockedOpen.return_value.__enter__.return_value.write.side_effect = partial_write

            assert BytesFileTool.append_bytes_file(self.sampleFile, b"new") == False
            assert BytesFileTool.get_file_size(self.sampleFile) == 3

            # No exception even if the original size can't be restored
            with mock.patch.object(os, "truncate", side_effect=OSError("denied")):
                assert BytesFileTool.append_bytes_file(self.sampleFile, b"new") == False
                assert BytesFileTool.get_file_size(self.sampleFile) == 4

        assert BytesFileTool.read_bytes_file(self.sampleFile) == b"oldn"

    def test_bytes_without_conversion(self):
        # Line endings, BOM and invalid utf-8 stay identical on all systems
        for content in (b"a\r\nb\nc\rd", b"\xef\xbb\xbftext", b"\xff\xfe\x80", b"before\x1aafter"):
            assert BytesFileTool.write_bytes_file(self.sampleFile, content) == True
            assert BytesFileTool.append_bytes_file(self.sampleFile, content) == True
            assert BytesFileTool.read_bytes_file(self.sampleFile) == content + content
            assert BytesFileTool.get_file_size(self.sampleFile) == len(content) * 2

    def test_bytes_symbolic_link(self):
        # The resolution is simulated: Windows can refuse the creation of a link
        targetFile = Path(self.tempDir.name).resolve() / "target.bin"
        assert BytesFileTool.write_bytes_file(str(targetFile), b"old") == True

        with mock.patch.object(Path, "resolve", return_value=targetFile):
            assert BytesFileTool.write_bytes_file(self.sampleFile, b"new") == True

        assert os.listdir(self.tempDir.name) == ["target.bin"]
        assert BytesFileTool.read_bytes_file(str(targetFile)) == b"new"

    def test_bytes_permissions(self):
        assert BytesFileTool.write_bytes_file(self.sampleFile, b"old") == True
        os.chmod(self.sampleFile, 0o600)
        permissions = BytesFileTool.get_file_permissions(self.sampleFile)

        assert BytesFileTool.write_bytes_file(self.sampleFile, b"new") == True
        assert BytesFileTool.get_file_permissions(self.sampleFile) == permissions
