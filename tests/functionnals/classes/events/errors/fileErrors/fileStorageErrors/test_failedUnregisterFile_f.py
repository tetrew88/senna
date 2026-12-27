"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.failedUnregisterFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterFile
    target = FileTarget()
