"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorTagsEvents.systemMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorTagsEvent
    target = SystemMonitorTarget()
