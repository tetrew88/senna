"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.failedSaveFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveFile
    target = FileTarget()
