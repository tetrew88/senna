"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedCreateBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateBytesLogFile
    target = BytesLogFileTarget()
