"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedResetEventMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetEventMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetEventMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetEventMonitorTimeToLive
    target = EventMonitorTarget()
