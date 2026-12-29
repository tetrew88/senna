"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorAccessErrors.eventMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorAccessDenied
    target = EventMonitorTarget()
