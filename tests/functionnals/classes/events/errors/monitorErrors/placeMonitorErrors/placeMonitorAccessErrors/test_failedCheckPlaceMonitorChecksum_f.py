"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAccessErrors.failedCheckPlaceMonitorChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPlaceMonitorChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPlaceMonitorChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPlaceMonitorChecksum
    target = PlaceMonitorTarget()