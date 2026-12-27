"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorComparisonEvents.monitorDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorDiffChecked
    target = MonitorTarget()
