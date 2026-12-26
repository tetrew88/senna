"""extra import"""
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from freezegun import freeze_time

"""core imports"""
from classes.tools.fileTools.jsonFileTool import *

class Test_jsonFileTool_u(unittest.TestCase):
    """
        testing class of the JsonFileTool

            attribute:
                jsonFileTool: class to test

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

                        is methods:
                            is_json_file

                        json methods:
                            refuse_json_constant

                        read methods:
                            read_json_file

                        write methods:
                            write_json_file
                            update_json_file

                failure cases:
                    json reading failure
                    json writing failure
                    json update failure

                portability cases:
                    encoding and line endings
                    BOM
                    symbolic link
                    permissions
    """

    @freeze_time("0001-01-01 01:01:01")
    def setUp(self):
        self.jsonFileTool = JsonFileTool(
            id=1,
            toolId=10,
            toolType="jsonFileTool",
            toolName="JsonFileTool",
            toolVersion="1.0.0",
            toolConfig={"encoding": "utf-8"},
            readOnly=False,
            classType="JsonFileTool",
            description="testDescription",
            extraData={"key": "value"},
            classId=5,
            classLevel=1,
            classCode=0x10,
            className="JsonFileTool",
            isActive=True,
            instanceVersion=1,
            classDescription="testClassDescription",
            tags=["jsonFileToolTag"],
            sourceName="testSource",
            timeToLive=60,
            priority=2
        )
        self.tempDir = tempfile.TemporaryDirectory()
        self.sampleFile = str(Path(self.tempDir.name) / "sample.json")

    def tearDown(self):
        self.tempDir.cleanup()

    @freeze_time("0001-01-01 01:01:01")
    def test_class_conformity(self):
        assert isinstance(self.jsonFileTool, JsonFileTool)
        assert isinstance(self.jsonFileTool, FileTool)
        assert isinstance(self.jsonFileTool, Tool)
        assert isinstance(self.jsonFileTool, MainClass)

        assert self.jsonFileTool.toolType == "jsonFileTool"
        assert self.jsonFileTool.toolName == "JsonFileTool"
        assert self.jsonFileTool.classType == "JsonFileTool"
        assert self.jsonFileTool.isConform == True

    @freeze_time("0001-01-01 01:01:01")
    def test_creation(self):
        defaultTool = JsonFileTool(readOnly=False)
        assert defaultTool.toolId == 2
        assert defaultTool.toolType == "jsonFileTool"
        assert defaultTool.toolName == "JsonFileTool"
        assert defaultTool.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTool(toolId="bad_int")

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_dict__(self):
        validDict = self.jsonFileTool.to_dict()
        createdTool = JsonFileTool.__init_from_dict__(validDict)

        assert isinstance(createdTool, JsonFileTool)
        assert isinstance(createdTool, Tool)
        assert createdTool.uuid == self.jsonFileTool.uuid
        assert createdTool.isConform == True

        with self.assertRaises(TypeError):
            JsonFileTool.__init_from_dict__(False)
        with self.assertRaises(KeyError):
            JsonFileTool.__init_from_dict__({"toolId": 1})

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_json__(self):
        createdTool = JsonFileTool.__init_from_json__(self.jsonFileTool.to_json())
        assert isinstance(createdTool, JsonFileTool)
        assert createdTool.uuid == self.jsonFileTool.uuid
        with self.assertRaises(TypeError):
            JsonFileTool.__init_from_json__(False)

    @freeze_time("0001-01-01 01:01:01")
    def test__init_from_bytes__(self):
        createdTool = JsonFileTool.__init_from_bytes__(self.jsonFileTool.to_bytes())
        assert isinstance(createdTool, JsonFileTool)
        assert createdTool.uuid == self.jsonFileTool.uuid
        with self.assertRaises(TypeError):
            JsonFileTool.__init_from_bytes__(False)

    def test_is_json_file(self):
        assert JsonFileTool.is_json_file(self.sampleFile) == False
        assert JsonFileTool.is_json_file(123) == False

        for content in ('{"key": 1}', "[]", "{}", "false", "null", "0", '""'):
            assert JsonFileTool.write_file(self.sampleFile, content) == True
            assert JsonFileTool.is_json_file(self.sampleFile) == True

        for content in ("", "{bad", '{"key": 1,}', "NaN"):
            assert JsonFileTool.write_file(self.sampleFile, content) == True
            assert JsonFileTool.is_json_file(self.sampleFile) == False

    def test_refuse_json_constant(self):
        with self.assertRaises(ValueError):
            JsonFileTool.refuse_json_constant("NaN")

    def test_read_and_write_json_file(self):
        for data in ({"key": [1, 2.5, None, True, {"sub": "value"}]}, [], {}, "text", 0, False, None):
            assert JsonFileTool.write_json_file(self.sampleFile, data) == True
            readData = JsonFileTool.read_json_file(self.sampleFile, defaultValue="failure")
            assert readData == data
            assert type(readData) == type(data)

        assert JsonFileTool.write_json_file(self.sampleFile, {"key": 1}, overwrite=False) == False
        assert JsonFileTool.read_json_file(self.sampleFile, defaultValue="failure") is None

        assert JsonFileTool.write_json_file(self.sampleFile, {"key": 1}, indent=2) == True
        assert JsonFileTool.read_file(self.sampleFile) == '{\n  "key": 1\n}\n'

        otherFile = str(Path(self.tempDir.name) / "other.json")
        assert JsonFileTool.write_json_file(otherFile, [1], overwrite=False) == True
        assert JsonFileTool.read_json_file(otherFile) == [1]

    def test_update_json_file(self):
        assert JsonFileTool.write_json_file(self.sampleFile, {"a": 1, "sub": {"x": 1, "y": 2}}) == True
        updateData = {"b": 2, "sub": {"y": 3}}

        assert JsonFileTool.update_json_file(self.sampleFile, updateData) == True
        assert JsonFileTool.read_json_file(self.sampleFile) == {"a": 1, "b": 2, "sub": {"x": 1, "y": 3}}
        assert updateData == {"b": 2, "sub": {"y": 3}}

    def test_json_reading_failure(self):
        assert JsonFileTool.read_json_file(self.sampleFile) == False
        assert JsonFileTool.read_json_file(self.sampleFile, defaultValue=None) is None

        for content in ("", "{bad", "[NaN]", "[Infinity]", "[-Infinity]"):
            assert JsonFileTool.write_file(self.sampleFile, content) == True
            assert JsonFileTool.read_json_file(self.sampleFile, defaultValue="failure") == "failure"

        assert JsonFileTool.write_file(self.sampleFile, "{}") == True
        assert JsonFileTool.read_json_file(self.sampleFile, encoding="badEncoding", defaultValue="failure") == "failure"

    def test_json_writing_failure(self):
        missingDirectoryFile = str(Path(self.tempDir.name) / "missing" / "sample.json")
        assert JsonFileTool.write_json_file(missingDirectoryFile, {}) == False
        assert JsonFileTool.write_json_file(self.tempDir.name, {}) == False
        assert JsonFileTool.write_json_file("", {}) == False
        assert JsonFileTool.write_json_file(123, {}) == False

        assert JsonFileTool.write_json_file(self.sampleFile, {"key": "old"}) == True

        for badData in ({1, 2}, object(), b"bytes", float("nan"), float("inf")):
            assert JsonFileTool.write_json_file(self.sampleFile, {"key": badData}) == False

        assert JsonFileTool.write_json_file(self.sampleFile, {}, encoding="badEncoding") == False
        assert JsonFileTool.write_json_file(self.sampleFile, {}, encoding=123) == False
        assert JsonFileTool.write_json_file(self.sampleFile, {}, overwrite="yes") == False
        assert JsonFileTool.write_json_file(self.sampleFile, {}, indent="4") == False
        assert JsonFileTool.write_json_file(self.sampleFile, "\u00e9", encoding="ascii") == False

        with mock.patch.object(Path, "write_bytes", side_effect=OSError("disk full")):
            assert JsonFileTool.write_json_file(self.sampleFile, {}) == False
        with mock.patch.object(os, "replace", side_effect=PermissionError("denied")):
            assert JsonFileTool.write_json_file(self.sampleFile, {}) == False
        with mock.patch.object(JsonFileTool, "copy_file", return_value=False):
            assert JsonFileTool.write_json_file(self.sampleFile, {}) == False

        # The existing file is intact and no temporary file stays
        assert JsonFileTool.read_json_file(self.sampleFile) == {"key": "old"}
        assert os.listdir(self.tempDir.name) == ["sample.json"]

    def test_json_update_failure(self):
        assert JsonFileTool.update_json_file(self.sampleFile, {"key": 1}) == False
        assert JsonFileTool.file_exists(self.sampleFile) == False

        assert JsonFileTool.write_json_file(self.sampleFile, [1]) == True
        assert JsonFileTool.update_json_file(self.sampleFile, {"key": 1}) == False
        assert JsonFileTool.read_json_file(self.sampleFile) == [1]

        assert JsonFileTool.write_json_file(self.sampleFile, {"key": "old"}) == True
        for badData in (None, [1], {1: "badKey"}, {"key": object()}):
            assert JsonFileTool.update_json_file(self.sampleFile, badData) == False
        assert JsonFileTool.read_json_file(self.sampleFile) == {"key": "old"}

    def test_json_encoding_and_line_endings(self):
        # Same bytes on all systems, accents stay readable in the file
        assert JsonFileTool.write_json_file(self.sampleFile, {"key": "\u00e9"}) == True
        assert Path(self.sampleFile).read_bytes() == '{\n    "key": "\u00e9"\n}\n'.encode("utf-8")

        Path(self.sampleFile).write_bytes(b'{\r\n    "key": 1\r\n}\r\n')
        assert JsonFileTool.read_json_file(self.sampleFile) == {"key": 1}

        assert JsonFileTool.write_json_file(self.sampleFile, {"key": "\u00e9"}, encoding="utf-16") == True
        assert JsonFileTool.read_json_file(self.sampleFile, encoding="utf-16") == {"key": "\u00e9"}
        assert JsonFileTool.is_json_file(self.sampleFile, encoding="utf-16") == True
        assert JsonFileTool.is_json_file(self.sampleFile) == False

    def test_json_bom(self):
        Path(self.sampleFile).write_bytes(b'\xef\xbb\xbf{"key": 1}')
        assert JsonFileTool.read_json_file(self.sampleFile) == {"key": 1}
        assert JsonFileTool.update_json_file(self.sampleFile, {"key": 2}) == True
        assert JsonFileTool.read_json_file(self.sampleFile) == {"key": 2}

    def test_json_symbolic_link(self):
        # The resolution is simulated: Windows can refuse the creation of a link
        targetFile = Path(self.tempDir.name).resolve() / "target.json"
        assert JsonFileTool.write_json_file(str(targetFile), {"key": "old"}) == True

        with mock.patch.object(Path, "resolve", return_value=targetFile):
            assert JsonFileTool.write_json_file(self.sampleFile, {"key": "new"}) == True

        assert os.listdir(self.tempDir.name) == ["target.json"]
        assert JsonFileTool.read_json_file(str(targetFile)) == {"key": "new"}

    def test_json_permissions(self):
        assert JsonFileTool.write_json_file(self.sampleFile, {"key": "old"}) == True
        os.chmod(self.sampleFile, 0o600)
        permissions = JsonFileTool.get_file_permissions(self.sampleFile)

        assert JsonFileTool.write_json_file(self.sampleFile, {"key": "new"}) == True
        assert JsonFileTool.get_file_permissions(self.sampleFile) == permissions
