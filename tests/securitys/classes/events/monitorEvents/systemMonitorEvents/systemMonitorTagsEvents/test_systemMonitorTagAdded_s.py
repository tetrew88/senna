"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorTagsEvents.systemMonitorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorTagAdded
    target = SystemMonitorTarget()
