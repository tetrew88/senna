"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedLockJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockJsonFile
    target = JsonFileTarget()
