"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedActivateJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateJsonFile
    target = JsonFileTarget()
