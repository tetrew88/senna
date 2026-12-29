"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorTagsEvents.modMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorTagsEvent
    target = ModMonitorTarget()
