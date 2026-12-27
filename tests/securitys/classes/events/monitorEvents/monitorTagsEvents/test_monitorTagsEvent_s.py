"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorTagsEvents.monitorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorTagsEvent
    target = MonitorTarget()
