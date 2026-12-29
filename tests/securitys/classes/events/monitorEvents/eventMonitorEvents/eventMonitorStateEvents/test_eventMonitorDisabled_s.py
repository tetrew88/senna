"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorDisabled
    target = EventMonitorTarget()
