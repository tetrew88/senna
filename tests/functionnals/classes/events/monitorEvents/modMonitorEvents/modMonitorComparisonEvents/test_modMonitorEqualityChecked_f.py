"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorComparisonEvents.modMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorEqualityChecked
    target = ModMonitorTarget()
