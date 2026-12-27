"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.failedSaveFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveFolder
    target = FolderTarget()
