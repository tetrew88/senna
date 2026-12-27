"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.folderErrors.folderStorageErrors.failedRegisterFolder import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterFolder_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterFolder

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterFolder
    target = FolderTarget()
