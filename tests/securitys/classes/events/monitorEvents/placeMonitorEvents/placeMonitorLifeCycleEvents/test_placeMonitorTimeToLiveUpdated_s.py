"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorTimeToLiveUpdated
    target = PlaceMonitorTarget()