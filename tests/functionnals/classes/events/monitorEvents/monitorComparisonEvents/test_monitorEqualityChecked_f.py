"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorComparisonEvents.monitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorEqualityChecked
    target = MonitorTarget()
