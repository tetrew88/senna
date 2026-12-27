"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileOperationErrors.fileWriteErrors.failedWriteFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWriteFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWriteFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWriteFile
    target = FileTarget()
