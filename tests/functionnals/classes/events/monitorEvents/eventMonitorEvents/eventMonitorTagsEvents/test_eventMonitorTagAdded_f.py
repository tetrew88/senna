"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorTagsEvents.eventMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorTagAdded
    target = EventMonitorTarget()
