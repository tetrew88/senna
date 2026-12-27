"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedDisableJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableJsonFile
    target = JsonFileTarget()
