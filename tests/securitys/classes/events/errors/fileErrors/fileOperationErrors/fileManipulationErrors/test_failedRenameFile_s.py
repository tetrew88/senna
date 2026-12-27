"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileManipulationErrors.failedRenameFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRenameFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRenameFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRenameFile
    target = FileTarget()
