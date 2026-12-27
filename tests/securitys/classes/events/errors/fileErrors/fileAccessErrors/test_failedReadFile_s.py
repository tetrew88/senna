"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.failedReadFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadFile
    target = FileTarget()
