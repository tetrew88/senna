"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedUnregisterJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterJsonFile
    target = JsonFileTarget()
