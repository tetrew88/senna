"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorLifeCycleErrors.failedUpdateEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateEventMonitor
    target = EventMonitorTarget()
