"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileWriteErrors.failedWriteJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedWriteJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedWriteJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedWriteJsonFile
    target = JsonFileTarget()
