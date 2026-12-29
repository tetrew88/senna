"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAccessEvents.eventMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorInspected
    target = EventMonitorTarget()
