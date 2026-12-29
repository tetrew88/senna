"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorStateEvents.eventMonitorActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorActivated
    target = EventMonitorTarget()
