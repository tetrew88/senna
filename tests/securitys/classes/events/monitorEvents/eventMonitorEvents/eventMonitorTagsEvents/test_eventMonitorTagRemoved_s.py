"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorTagsEvents.eventMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorTagRemoved
    target = EventMonitorTarget()
