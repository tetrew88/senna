"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.eventMonitorAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorAccessError
    target = EventMonitorTarget()
