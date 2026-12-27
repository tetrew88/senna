"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.failedCheckJsonLogFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckJsonLogFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckJsonLogFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckJsonLogFileChecksum
    target = JsonLogFileTarget()
