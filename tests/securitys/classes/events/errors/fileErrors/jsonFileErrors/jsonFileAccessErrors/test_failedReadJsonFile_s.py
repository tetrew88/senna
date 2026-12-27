"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.failedReadJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadJsonFile
    target = JsonFileTarget()
