"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.failedUnregisterFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterFile
    target = FileTarget()
