"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.failedCheckLogFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckLogFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckLogFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckLogFileChecksum
    target = LogFileTarget()
