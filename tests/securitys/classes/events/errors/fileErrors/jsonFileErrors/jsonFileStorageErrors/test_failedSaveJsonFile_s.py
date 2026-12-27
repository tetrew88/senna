"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedSaveJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveJsonFile
    target = JsonFileTarget()
