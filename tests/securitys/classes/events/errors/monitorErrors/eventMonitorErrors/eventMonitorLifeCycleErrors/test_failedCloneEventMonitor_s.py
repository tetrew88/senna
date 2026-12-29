"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedCloneEventMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneEventMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneEventMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneEventMonitor
    target = EventMonitorTarget()
