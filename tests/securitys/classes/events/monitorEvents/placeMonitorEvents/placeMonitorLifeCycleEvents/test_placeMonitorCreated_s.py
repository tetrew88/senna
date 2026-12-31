"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorCreated
    target = PlaceMonitorTarget()