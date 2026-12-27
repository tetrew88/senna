"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedResetJsonLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetJsonLogFileTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetJsonLogFileTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetJsonLogFileTimeToLive
    target = JsonLogFileTarget()
