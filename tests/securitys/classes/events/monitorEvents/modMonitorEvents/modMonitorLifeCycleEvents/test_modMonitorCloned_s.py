"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorCloned
    target = ModMonitorTarget()
