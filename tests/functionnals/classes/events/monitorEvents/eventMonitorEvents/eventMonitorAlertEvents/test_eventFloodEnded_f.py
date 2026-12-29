"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorAlertEvents.eventFloodEnded import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventFloodEnded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventFloodEnded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventFloodEnded
    target = EventMonitorTarget()
