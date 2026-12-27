"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedUnlockJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockJsonFile
    target = JsonFileTarget()
