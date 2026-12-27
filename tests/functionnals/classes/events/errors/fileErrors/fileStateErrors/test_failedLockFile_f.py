"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedLockFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockFile
    target = FileTarget()
