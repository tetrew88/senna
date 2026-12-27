"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.failedRegisterFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterFile
    target = FileTarget()
