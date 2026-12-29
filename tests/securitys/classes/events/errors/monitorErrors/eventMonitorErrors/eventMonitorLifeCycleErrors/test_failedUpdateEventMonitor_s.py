"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedUpdateEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateEventMonitor
    target = EventMonitorTarget()
