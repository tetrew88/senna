"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedCloneEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneEventMonitor
    target = EventMonitorTarget()
