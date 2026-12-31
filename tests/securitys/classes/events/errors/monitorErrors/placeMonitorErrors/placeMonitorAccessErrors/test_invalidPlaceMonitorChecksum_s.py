"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAccessErrors.invalidPlaceMonitorChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidPlaceMonitorChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidPlaceMonitorChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidPlaceMonitorChecksum
    target = PlaceMonitorTarget()