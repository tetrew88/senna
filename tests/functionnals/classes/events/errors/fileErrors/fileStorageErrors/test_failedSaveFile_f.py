"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.failedSaveFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveFile
    target = FileTarget()
