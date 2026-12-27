"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileManipulationErrors.failedCopyJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopyJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopyJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopyJsonFile
    target = JsonFileTarget()
