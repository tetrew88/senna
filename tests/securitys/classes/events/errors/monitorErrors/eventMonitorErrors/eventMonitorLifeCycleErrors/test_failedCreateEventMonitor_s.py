"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedCreateEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateEventMonitor
    target = EventMonitorTarget()
