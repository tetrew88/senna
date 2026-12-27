"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedInitializeBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeBytesLogFile
    target = BytesLogFileTarget()
