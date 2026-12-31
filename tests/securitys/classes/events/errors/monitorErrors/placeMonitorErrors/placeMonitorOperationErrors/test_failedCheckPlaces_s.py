"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.failedCheckPlaces import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPlaces_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPlaces

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPlaces
    target = PlaceMonitorTarget()