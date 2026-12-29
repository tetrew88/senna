"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedResetEventMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetEventMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetEventMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetEventMonitorTimeToLive
    target = EventMonitorTarget()
