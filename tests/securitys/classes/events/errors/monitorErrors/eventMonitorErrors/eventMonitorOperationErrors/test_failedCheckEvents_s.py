"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.failedCheckEvents import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckEvents_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckEvents

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckEvents
    target = EventMonitorTarget()
