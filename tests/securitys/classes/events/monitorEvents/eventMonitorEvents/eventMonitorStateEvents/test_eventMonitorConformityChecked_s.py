"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorConformityChecked
    target = EventMonitorTarget()
