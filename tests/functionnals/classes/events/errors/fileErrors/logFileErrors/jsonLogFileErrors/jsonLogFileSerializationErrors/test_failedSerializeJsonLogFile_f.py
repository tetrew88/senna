"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileSerializationErrors.failedSerializeJsonLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeJsonLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeJsonLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeJsonLogFile
    target = JsonLogFileTarget()
