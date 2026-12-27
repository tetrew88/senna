"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileManipulationErrors.failedMoveFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedMoveFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedMoveFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedMoveFile
    target = FileTarget()
