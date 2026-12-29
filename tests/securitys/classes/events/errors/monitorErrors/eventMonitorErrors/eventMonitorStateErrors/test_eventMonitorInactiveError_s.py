"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStateErrors.eventMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorInactiveError
    target = EventMonitorTarget()
