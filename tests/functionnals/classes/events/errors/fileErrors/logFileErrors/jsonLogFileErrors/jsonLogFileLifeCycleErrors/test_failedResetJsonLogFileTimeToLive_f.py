"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedResetJsonLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetJsonLogFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetJsonLogFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetJsonLogFileTimeToLive
    target = JsonLogFileTarget()
