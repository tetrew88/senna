"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.failedStartEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartEventMonitor
    target = EventMonitorTarget()
