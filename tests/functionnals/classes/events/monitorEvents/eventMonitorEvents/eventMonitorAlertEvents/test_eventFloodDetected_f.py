"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventFloodDetected import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventFloodDetected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventFloodDetected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventFloodDetected
    target = EventMonitorTarget()
