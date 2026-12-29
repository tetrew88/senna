"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorComparisonEvents.modMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorDiffChecked
    target = ModMonitorTarget()
