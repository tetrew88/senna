"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedUnlockFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockFile
    target = FileTarget()
