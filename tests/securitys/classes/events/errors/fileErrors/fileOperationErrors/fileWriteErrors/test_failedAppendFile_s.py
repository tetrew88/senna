"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileWriteErrors.failedAppendFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAppendFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAppendFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAppendFile
    target = FileTarget()
