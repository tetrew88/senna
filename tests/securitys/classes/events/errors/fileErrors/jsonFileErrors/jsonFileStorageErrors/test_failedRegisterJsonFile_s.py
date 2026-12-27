"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedRegisterJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterJsonFile
    target = JsonFileTarget()
