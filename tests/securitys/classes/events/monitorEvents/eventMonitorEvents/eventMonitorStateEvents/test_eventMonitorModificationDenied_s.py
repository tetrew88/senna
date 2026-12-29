"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorModificationDenied
    target = EventMonitorTarget()
