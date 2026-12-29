"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventFloodEnded import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventFloodEnded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventFloodEnded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventFloodEnded
    target = EventMonitorTarget()
