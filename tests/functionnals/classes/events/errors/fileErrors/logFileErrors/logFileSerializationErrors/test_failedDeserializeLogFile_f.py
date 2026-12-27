"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileSerializationErrors.failedDeserializeLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeLogFile
    target = LogFileTarget()
