"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorComparisonEvents.placeMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorDiffChecked
    target = PlaceMonitorTarget()