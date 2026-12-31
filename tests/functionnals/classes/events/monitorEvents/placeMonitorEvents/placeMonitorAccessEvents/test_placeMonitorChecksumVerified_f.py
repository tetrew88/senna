"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorAccessEvents.placeMonitorChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeMonitorChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceMonitorChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceMonitorChecksumVerified
    target = PlaceMonitorTarget()