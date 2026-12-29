"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorAccessEvents.modMonitorInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorInspected
    target = ModMonitorTarget()
