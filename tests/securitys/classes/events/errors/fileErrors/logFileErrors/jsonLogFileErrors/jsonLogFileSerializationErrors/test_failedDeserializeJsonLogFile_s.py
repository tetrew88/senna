"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileSerializationErrors.failedDeserializeJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeJsonLogFile
    target = JsonLogFileTarget()
