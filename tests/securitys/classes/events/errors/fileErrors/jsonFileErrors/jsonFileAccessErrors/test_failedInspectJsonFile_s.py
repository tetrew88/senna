"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.failedInspectJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectJsonFile
    target = JsonFileTarget()
