"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorTimeToLiveResetted
    target = PlaceMonitorTarget()