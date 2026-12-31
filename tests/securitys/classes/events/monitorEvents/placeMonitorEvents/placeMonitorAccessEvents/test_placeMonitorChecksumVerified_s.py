"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorAccessEvents.placeMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeMonitorChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceMonitorChecksumVerified
    target = PlaceMonitorTarget()