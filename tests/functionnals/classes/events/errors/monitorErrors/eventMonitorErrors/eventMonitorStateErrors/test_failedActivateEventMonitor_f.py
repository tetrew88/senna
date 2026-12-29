"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedActivateEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateEventMonitor
    target = EventMonitorTarget()
