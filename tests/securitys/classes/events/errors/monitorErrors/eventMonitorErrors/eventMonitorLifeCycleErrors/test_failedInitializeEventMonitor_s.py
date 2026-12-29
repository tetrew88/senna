"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedInitializeEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeEventMonitor
    target = EventMonitorTarget()
