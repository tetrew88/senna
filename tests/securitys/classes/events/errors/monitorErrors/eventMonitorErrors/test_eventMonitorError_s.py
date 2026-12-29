"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorError
    target = EventMonitorTarget()
