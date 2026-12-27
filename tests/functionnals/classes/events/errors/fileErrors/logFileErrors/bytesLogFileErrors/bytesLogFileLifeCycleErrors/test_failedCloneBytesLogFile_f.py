"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedCloneBytesLogFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneBytesLogFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneBytesLogFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneBytesLogFile
    target = BytesLogFileTarget()
