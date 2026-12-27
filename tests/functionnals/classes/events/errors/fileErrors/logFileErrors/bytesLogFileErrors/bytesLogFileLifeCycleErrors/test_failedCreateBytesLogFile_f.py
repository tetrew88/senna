"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedCreateBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateBytesLogFile
    target = BytesLogFileTarget()
