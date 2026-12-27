"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedLoadJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadJsonFile
    target = JsonFileTarget()
