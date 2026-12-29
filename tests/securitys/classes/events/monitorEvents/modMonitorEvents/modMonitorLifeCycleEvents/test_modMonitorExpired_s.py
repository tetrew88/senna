"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorLifeCycleEvents.modMonitorExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorExpired
    target = ModMonitorTarget()
