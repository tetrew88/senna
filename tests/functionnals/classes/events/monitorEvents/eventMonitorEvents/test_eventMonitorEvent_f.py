"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorEvent
    target = EventMonitorTarget()
