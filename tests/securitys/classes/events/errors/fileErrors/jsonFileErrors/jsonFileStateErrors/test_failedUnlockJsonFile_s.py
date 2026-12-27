"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedUnlockJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockJsonFile
    target = JsonFileTarget()
