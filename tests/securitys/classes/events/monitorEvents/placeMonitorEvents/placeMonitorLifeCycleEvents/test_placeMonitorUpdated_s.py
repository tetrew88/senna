"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorUpdated
    target = PlaceMonitorTarget()