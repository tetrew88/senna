"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorTagsEvents.eventMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorTagsEvent
    target = EventMonitorTarget()
