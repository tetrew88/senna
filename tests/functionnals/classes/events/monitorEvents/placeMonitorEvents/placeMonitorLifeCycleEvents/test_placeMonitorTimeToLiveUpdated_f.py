"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorTimeToLiveUpdated
    target = PlaceMonitorTarget()