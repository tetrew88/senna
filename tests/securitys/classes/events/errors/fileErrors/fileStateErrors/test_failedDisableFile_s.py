"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedDisableFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableFile
    target = FileTarget()
