"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorTagsEvents.eventMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorTagsEvent
    target = EventMonitorTarget()
