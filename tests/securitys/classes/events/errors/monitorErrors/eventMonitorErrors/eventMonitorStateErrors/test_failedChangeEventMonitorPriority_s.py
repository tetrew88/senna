"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.failedChangeEventMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeEventMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeEventMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeEventMonitorPriority
    target = EventMonitorTarget()
