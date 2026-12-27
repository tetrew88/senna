"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileLifeCycleErrors.failedUpdateJsonLogFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonLogFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonLogFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonLogFileTimeToLive
    target = JsonLogFileTarget()
