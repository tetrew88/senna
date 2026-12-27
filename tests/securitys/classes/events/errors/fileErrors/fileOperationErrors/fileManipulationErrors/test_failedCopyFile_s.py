"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileManipulationErrors.failedCopyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCopyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCopyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCopyFile
    target = FileTarget()
