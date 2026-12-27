"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedUnlockFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockFile
    target = FileTarget()
