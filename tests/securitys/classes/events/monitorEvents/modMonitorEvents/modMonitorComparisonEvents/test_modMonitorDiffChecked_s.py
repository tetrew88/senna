"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorComparisonEvents.modMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorDiffChecked
    target = ModMonitorTarget()
