"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.failedUnregisterFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterFolder
    target = FolderTarget()
