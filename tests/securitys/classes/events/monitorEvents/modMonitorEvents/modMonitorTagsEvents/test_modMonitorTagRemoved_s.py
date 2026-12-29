"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorTagsEvents.modMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorTagRemoved
    target = ModMonitorTarget()
