"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.folderStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_folderStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FolderStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FolderStorageError
    target = FolderTarget()
