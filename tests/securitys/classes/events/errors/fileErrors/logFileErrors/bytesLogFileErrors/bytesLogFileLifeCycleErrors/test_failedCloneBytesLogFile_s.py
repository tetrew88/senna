"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.bytesLogFileErrors.bytesLogFileLifeCycleErrors.failedCloneBytesLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneBytesLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneBytesLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneBytesLogFile
    target = BytesLogFileTarget()
