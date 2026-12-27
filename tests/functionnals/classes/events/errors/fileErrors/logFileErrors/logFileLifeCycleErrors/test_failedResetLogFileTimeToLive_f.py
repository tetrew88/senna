"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedResetLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetLogFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetLogFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetLogFileTimeToLive
    target = LogFileTarget()
