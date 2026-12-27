"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedInitializeBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeBytesLogFile
    target = BytesLogFileTarget()
