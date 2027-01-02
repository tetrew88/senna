"""extra import"""
import json
import unittest
from unittest import mock

"""core imports"""
from classes.storages.folderElementStorage import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testStorages import *

class Test_folderElementStorage_u(StoragesTests, CommonClassTests_u, unittest.TestCase):
    """
        testing class of the FolderElementStorage

            heritage:
                StoragesTests
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                file names
                elements
                files of the user
                folder which can not be used
                data version
    """

    coreClass = FolderElementStorage

    def setUp(self):
        StoragesTests.setUp(self)
        self.folder = os.path.join(self.directory, "elements")
        self.instance = FolderElementStorage(folderPath=self.folder, readOnly=False)

    def test_creation(self):
        assert self.instance.isConform == True

        with self.assertRaises(TypeError):
            FolderElementStorage(folderPath=1)
        with self.assertRaises(TypeError):
            self.instance.folderPath = 1
        with self.assertRaises(PermissionError):
            FolderElementStorage().folderPath = ""
        assert self.instance.update({"folderPath": "a", "unknown": 1}) == self.instance.update({"storageName": "b"}) == True
        assert self.instance.update({}) == self.instance.update(1) == FolderElementStorage().update({"folderPath": "a"}) == False
        assert "folderPath: a" in str(self.instance) and "storageName: b" in str(self.instance)

        other = FolderElementStorage(readOnly=False)
        assert other.from_dict(self.instance.to_dict()) == True
        for badData in [1, {}, {**self.instance.to_dict(), "id": "bad"}]:
            assert other.from_dict(badData) == False
        assert FolderElementStorage().from_dict(self.instance.to_dict()) == False
        with mock.patch.object(ElementStorage, "to_dict", return_value=False):
            assert self.instance.to_dict() == {}
        with mock.patch.object(ElementStorage, "from_dict", return_value=False):
            assert other.from_dict(self.instance.to_dict()) == False

        self.instance._folderPath = 1
        assert (self.instance.isConform, str(self.instance)) == (False, "class not conform")
        self.instance._id = "bad"
        assert self.instance.check_attributes_conformity() == False

    def test_file_names(self):
        assert all(FolderElementStorage.check_file_name_conformity(name) for name in ("a", "mon thème", "a.b", "console"))

        for badName in ("", 1, "a" * 101, ".a", " a", "a.", "a ", "a/b", "a\\b", "..", "a:b", "a\nb", "CON", "nul", "com1", "aux.b"):
            assert FolderElementStorage.check_file_name_conformity(badName) == False, badName
            assert self.instance.get_element_path(badName) == ""
            assert self.instance.save_element({"uuid": badName}) == False

        assert FolderElementStorage().get_element_path("a") == ""
        assert os.path.exists(self.folder) == False

    def test_elements(self):
        assert (self.instance.is_ready(), self.instance.read_elements()) == (True, [])
        assert self.instance.save_element({"uuid": "b", "count": 1}) == self.instance.save_element({"uuid": "a"}) == True
        assert self.instance.change_element("b", lambda element: {**element, "count": 2}) == True
        assert self.instance.read_elements() == [{"uuid": "a"}, {"uuid": "b", "count": 2}]

        # the uuid is only the name of the file
        with open(os.path.join(self.folder, "b.json"), encoding="utf-8") as file:
            assert json.load(file) == {"count": 2}

        assert self.instance.remove_element("b") == True
        assert self.instance.remove_element("b") == False
        assert os.listdir(self.folder) == ["a.json"]

    def test_files_of_the_user(self):
        os.makedirs(self.folder)

        for name, content in (("a.json", '{"uuid": "other", "count": 1}'), ("bad.json", "{"), ("list.json", "[]"), ("text.txt", "{}"), (".hidden.json", "{}")):
            with open(os.path.join(self.folder, name), "w", encoding="utf-8") as file:
                file.write(content)

        assert self.instance.read_elements() == [{"uuid": "a", "count": 1}]
        # a damaged file is never erased by a change of the other ones
        assert self.instance.remove_element("a") == True
        assert sorted(os.listdir(self.folder)) == [".hidden.json", "bad.json", "list.json", "text.txt"]

    def test_folder_which_can_not_be_used(self):
        assert (FolderElementStorage().is_ready(), FolderElementStorage().read_elements()) == (False, None)
        assert self.instance.save_element({"uuid": "a"}) == True

        with mock.patch("os.listdir", side_effect=OSError):
            assert (self.instance.read_elements(), self.instance.save_element({"uuid": "b"}), self.instance.write_data({"elements": []})) == (None, False, False)
        with mock.patch("os.remove", side_effect=OSError):
            assert self.instance.remove_element("a") == False
        with mock.patch.object(JsonFileTool, "write_json_file", return_value=False):
            assert self.instance.save_element({"uuid": "b"}) == False

        # a file has the place of the folder
        self.instance.folderPath = os.path.join(self.folder, "a.json")
        assert (self.instance.is_ready(), self.instance.save_element({"uuid": "b"}), self.instance.get_data_version()) == (False, False, None)

    def test_data_version(self):
        assert self.instance.get_data_version() is None
        self.instance.save_element({"uuid": "a"})
        version = self.instance.get_data_version()
        assert version == self.instance.get_data_version()
        self.instance.save_element({"uuid": "b"})
        assert version != self.instance.get_data_version()

        with mock.patch("os.scandir", side_effect=OSError):
            assert self.instance.get_data_version() is None
