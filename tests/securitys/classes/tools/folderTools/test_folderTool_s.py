"""extra import"""
import errno
import json
import os
import shutil
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
from unittest import mock
from freezegun import freeze_time

"""core imports"""
from classes.tools.folderTools.folderTool import *

class Test_folderTool_s(unittest.TestCase):
    """
        security testing class of the FolderTool

            test scenarios:
                1. Read-only bypass attempts on FolderTool instance
                2. Cross-platform path traversal protection in the rename
                3. Root of the disk & user directory never renamed, moved or deleted
                4. Explicit choice needed for delete a folder with its content
                5. Folder copied or moved inside itself, existing destination
                6. Links never followed (loops, deletion of the target)
                7. Failure of a move to an other disk: the data are kept
                8. Malicious & malformed payloads injection
                9. Boundary & oversized payload resilience
                10. Cryptographic checksum integrity & tampering detection
    """

    @freeze_time("2026-01-01 00:00:00")
    def setUp(self):
        self.tempDir = tempfile.TemporaryDirectory()
        self.directory = FolderTool.get_folder_path(self.tempDir.name)
        self.secretFolder = str(Path(self.directory) / "secret")
        self.secretFile = Path(self.secretFolder) / "secret.txt"
        FolderTool.create_folder(self.secretFolder)
        self.secretFile.write_bytes(b"secret")

        self.lockedTool = FolderTool(
            id=1,
            toolId=10,
            toolType="folderTool",
            toolName="FolderTool",
            toolVersion="1.0.0",
            toolConfig={"safeMode": True},
            readOnly=True
        )
        self.writableTool = FolderTool(
            id=2,
            toolId=20,
            toolType="folderTool",
            toolName="FolderTool",
            toolVersion="1.0.0",
            readOnly=False
        )

    def tearDown(self):
        self.tempDir.cleanup()

    def test_security_readonly_bypass_attempts(self):
        for attrName, maliciousValue in [("toolName", "Forged"), ("toolConfig", {"safeMode": False}), ("readOnly", False)]:
            with self.assertRaises(PermissionError):
                setattr(self.lockedTool, attrName, maliciousValue)

        assert self.lockedTool.configure({"safeMode": False}) == False
        assert self.lockedTool.update({"toolName": "Forged", "readOnly": False}) == False
        assert self.lockedTool.readOnly == True

    def test_security_path_traversal_protection(self):
        for traversalName in ["../evil", "..\\evil", "/etc", "C:\\evil", "D:evil", "evil:hidden", "sub/evil", "sub\\evil", ".", "..", ""]:
            assert FolderTool.rename_folder(self.secretFolder, traversalName) == False

        assert FolderTool.folder_exists(self.secretFolder) == True
        assert os.listdir(self.directory) == ["secret"]

    def test_security_protected_folders_never_touched(self):
        # the deletions are simulated: nothing can be lost, even if a protection fails
        with (mock.patch.object(shutil, "rmtree") as rmtree, mock.patch.object(os, "rmdir") as rmdir,
              mock.patch.object(os, "unlink") as unlink, mock.patch.object(os, "rename") as rename):
            rootFolder = Path(self.directory).anchor
            userDirectory = str(Path.home())

            for protectedFolder in [rootFolder, userDirectory, "~", str(Path(userDirectory).parent), str(Path(userDirectory) / "sub" / "..")]:
                assert FolderTool.delete_folder(protectedFolder) == False
                assert FolderTool.delete_folder(protectedFolder, deleteContent=True) == False
                assert FolderTool.rename_folder(protectedFolder, "evil") == False
                assert FolderTool.move_folder(protectedFolder, str(Path(self.directory) / "evil")) == False

            for simulatedMethod in [rmtree, rmdir, unlink, rename]:
                assert simulatedMethod.called == False

    def test_security_folder_with_content_needs_explicit_choice(self):
        assert FolderTool.delete_folder(self.secretFolder) == False
        for badChoice in [1, "True", None]:
            assert FolderTool.delete_folder(self.secretFolder, deleteContent=badChoice) == False
        assert self.secretFile.read_bytes() == b"secret"

        assert FolderTool.delete_folder(str(self.secretFile), deleteContent=True) == False
        assert self.secretFile.read_bytes() == b"secret"

    def test_security_folder_inside_itself(self):
        subfolder = str(Path(self.secretFolder) / "sub")
        assert FolderTool.create_folder(subfolder) == True

        for destination in [str(Path(self.secretFolder) / "copy"), str(Path(subfolder) / "copy"), self.secretFolder, self.secretFolder + "/../secret/copy"]:
            assert FolderTool.copy_folder(self.secretFolder, destination) == False
            assert FolderTool.move_folder(self.secretFolder, destination) == False

        assert sorted(os.listdir(self.secretFolder)) == ["secret.txt", "sub"]
        assert os.listdir(subfolder) == []

    def test_security_existing_destination_never_replaced(self):
        otherFolder = Path(self.directory) / "other"
        assert FolderTool.create_folder(str(otherFolder)) == True

        for destination in [str(otherFolder), str(self.secretFile)]:
            assert FolderTool.copy_folder(self.secretFolder, destination) == False
            assert FolderTool.move_folder(self.secretFolder, destination) == False
            assert FolderTool.move_folder(str(otherFolder), destination) == False
        assert FolderTool.rename_folder(self.secretFolder, "other") == False

        assert os.listdir(otherFolder) == []
        assert self.secretFile.read_bytes() == b"secret"

    def test_security_links_never_followed(self):
        workFolder = Path(self.directory) / "work"
        linkPath = workFolder / "link"
        loopPath = workFolder / "loop"
        assert FolderTool.create_folder(str(workFolder)) == True

        try:
            os.symlink(self.secretFolder, linkPath, target_is_directory=True)
            os.symlink(workFolder, loopPath, target_is_directory=True)
        except OSError:
            self.skipTest("this system refuses the creation of links without specific rights")

        # the loop is not opened, and the content of the target is not counted
        assert FolderTool.analyze_folder(str(workFolder)) == {"size": 0, "fileCount": 0, "subfolderCount": 2, "contentIsComplete": True}
        assert FolderTool.is_folder_link(str(linkPath)) == True
        assert FolderTool.get_folder_path(str(linkPath)) == self.secretFolder

        # the copy keeps the links
        copyFolder = Path(self.directory) / "copy"
        assert FolderTool.copy_folder(str(workFolder), str(copyFolder)) == True
        assert (copyFolder / "link").is_symlink() == True

        # a copy inside the folder by a link is refused
        assert FolderTool.copy_folder(self.secretFolder, str(linkPath / "copy")) == False
        assert FolderTool.move_folder(self.secretFolder, str(linkPath / "copy")) == False

        # the deletion of the links never deletes the target
        assert FolderTool.delete_folder(str(linkPath), deleteContent=True) == True
        assert linkPath.is_symlink() == False
        assert FolderTool.delete_folder(str(copyFolder), deleteContent=True) == True
        assert self.secretFile.read_bytes() == b"secret"

    def test_security_other_disk_failure_keeps_the_data(self):
        movedFolder = str(Path(self.directory) / "moved")
        realRename = os.rename

        def other_disk_rename(source, destination):
            if str(source) == self.secretFolder:
                raise OSError(errno.EXDEV, "other disk")
            realRename(source, destination)

        # the original can not be deleted after the copy: the copy is complete and kept
        with (mock.patch.object(os, "rename", side_effect=other_disk_rename),
              mock.patch.object(FolderTool, "delete_folder", return_value=False)):
            assert FolderTool.move_folder(self.secretFolder, movedFolder) == False

        assert self.secretFile.read_bytes() == b"secret"
        assert (Path(movedFolder) / "secret.txt").read_bytes() == b"secret"

    def test_security_malicious_and_corrupted_payloads(self):
        for payload in ["", "{invalid_json", "[]", "null", "12345", '"just_a_string"']:
            assert self.writableTool.from_json(payload) == False

        for badBytes in [b"\xff\xfe\xfd", b"\x80\x81\x82", b"{incomplete", b""]:
            assert self.writableTool.from_bytes(badBytes) == False

        for badPath in [None, 123, b"secret", ["secret"], "", "   ", "bad\0path", "a" * 100_000]:
            assert FolderTool.folder_exists(badPath) == False
            assert FolderTool.get_folder_metadata(badPath, includeContent=True) == {}
            assert FolderTool.get_folder_files(badPath) == False
            assert FolderTool.create_folder(badPath) == False
            assert FolderTool.rename_folder(badPath, "new") == False
            assert FolderTool.copy_folder(badPath, badPath) == False
            assert FolderTool.move_folder(badPath, badPath) == False
            assert FolderTool.delete_folder(badPath, deleteContent=True) == False
            assert FolderTool.copy_folder(self.secretFolder, badPath) == False
            assert FolderTool.move_folder(self.secretFolder, badPath) == False

        assert self.secretFile.read_bytes() == b"secret"

    def test_security_oversized_payload_resilience(self):
        largeName = "F" * 100_000
        self.writableTool.toolName = largeName
        assert len(self.writableTool.toolName) == 100_000
        assert self.writableTool.isConform == True
        assert isinstance(self.writableTool.to_bytes(), bytes)

    @freeze_time("2026-01-01 00:00:00")
    def test_security_checksum_tampering_detection(self):
        tool = FolderTool(id=10, toolId=55, toolConfig={"safe": True}, readOnly=False)
        exported = tool.to_dict()
        trustedChecksum = exported["checksum"]
        assert tool.checksum == trustedChecksum

        tamperedData = exported.copy()
        tamperedData["toolConfig"] = {"safe": False}
        rebuiltTool = FolderTool(readOnly=False)
        assert rebuiltTool.from_dict(tamperedData) == True
        assert rebuiltTool.checksum != trustedChecksum