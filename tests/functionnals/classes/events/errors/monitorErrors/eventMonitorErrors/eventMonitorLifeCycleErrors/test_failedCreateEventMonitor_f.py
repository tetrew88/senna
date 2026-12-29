"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedCreateEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateEventMonitor
    target = EventMonitorTarget()
