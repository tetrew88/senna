"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorTagsEvents.eventMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_eventMonitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the EventMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = EventMonitorTagsUpdated
    target = EventMonitorTarget()
