"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedLockJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockJsonFile
    target = JsonFileTarget()
