"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorInitialized
    target = ModMonitorTarget()
