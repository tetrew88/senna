"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorConformityChecked
    target = EventMonitorTarget()
