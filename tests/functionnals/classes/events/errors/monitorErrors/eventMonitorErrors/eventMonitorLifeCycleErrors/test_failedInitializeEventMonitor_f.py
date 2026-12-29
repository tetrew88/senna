"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedInitializeEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeEventMonitor
    target = EventMonitorTarget()
