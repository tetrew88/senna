"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedUpdateBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBytesLogFile
    target = BytesLogFileTarget()
