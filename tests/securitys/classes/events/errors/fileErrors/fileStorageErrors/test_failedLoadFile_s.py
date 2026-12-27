"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.failedLoadFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadFile
    target = FileTarget()
