"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorTagsEvents.modMonitorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorTagAdded
    target = ModMonitorTarget()
