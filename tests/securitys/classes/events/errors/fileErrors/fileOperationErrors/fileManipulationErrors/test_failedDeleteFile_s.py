"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileManipulationErrors.failedDeleteFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeleteFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeleteFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeleteFile
    target = FileTarget()
