"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorTagsEvents.systemMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMonitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMonitorTagRemoved
    target = SystemMonitorTarget()
