"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorComparisonEvents.monitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorDiffChecked
    target = MonitorTarget()
