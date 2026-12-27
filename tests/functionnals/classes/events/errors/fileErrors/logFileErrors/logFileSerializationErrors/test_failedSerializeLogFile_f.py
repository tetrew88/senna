"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileSerializationErrors.failedSerializeLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeLogFile
    target = LogFileTarget()
