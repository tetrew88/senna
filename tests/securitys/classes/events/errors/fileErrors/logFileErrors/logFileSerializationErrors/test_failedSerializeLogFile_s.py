"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileSerializationErrors.failedSerializeLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeLogFile
    target = LogFileTarget()
