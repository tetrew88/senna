"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedLockFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockFile
    target = FileTarget()
