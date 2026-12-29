"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedUpdateEventMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEventMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEventMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEventMonitorTimeToLive
    target = EventMonitorTarget()
