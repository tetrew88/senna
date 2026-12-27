"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedActivateFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateFile
    target = FileTarget()
