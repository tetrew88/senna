"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileLifeCycleErrors.failedUpdateLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateLogFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateLogFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateLogFileTimeToLive
    target = LogFileTarget()
