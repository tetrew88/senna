"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventFloodDetected import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventFloodDetected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventFloodDetected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventFloodDetected
    target = EventMonitorTarget()
