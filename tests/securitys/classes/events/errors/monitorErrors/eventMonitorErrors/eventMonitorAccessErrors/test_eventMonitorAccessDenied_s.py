"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.eventMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorAccessDenied
    target = EventMonitorTarget()
