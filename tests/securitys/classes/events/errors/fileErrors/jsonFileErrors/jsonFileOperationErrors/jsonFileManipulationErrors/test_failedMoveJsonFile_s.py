"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileManipulationErrors.failedMoveJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveJsonFile
    target = JsonFileTarget()
