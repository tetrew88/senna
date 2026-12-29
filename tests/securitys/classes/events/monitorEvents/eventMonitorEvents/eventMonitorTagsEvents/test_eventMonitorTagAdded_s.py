"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorTagsEvents.eventMonitorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorTagAdded
    target = EventMonitorTarget()
