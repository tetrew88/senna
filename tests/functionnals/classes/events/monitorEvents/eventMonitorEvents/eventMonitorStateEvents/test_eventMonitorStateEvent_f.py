"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorStateEvent
    target = EventMonitorTarget()
