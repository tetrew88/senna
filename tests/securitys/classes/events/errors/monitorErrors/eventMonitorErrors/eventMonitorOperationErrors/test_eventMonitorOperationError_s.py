"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorOperationErrors.eventMonitorOperationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorOperationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorOperationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorOperationError
    target = EventMonitorTarget()
