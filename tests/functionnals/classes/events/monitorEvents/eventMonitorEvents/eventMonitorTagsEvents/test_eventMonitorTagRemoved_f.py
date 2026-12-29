"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.eventMonitorEvents.eventMonitorTagsEvents.eventMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventMonitorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventMonitorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventMonitorTagRemoved
    target = EventMonitorTarget()
