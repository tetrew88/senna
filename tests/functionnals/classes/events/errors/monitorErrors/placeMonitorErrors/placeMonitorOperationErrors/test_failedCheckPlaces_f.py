"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorOperationErrors.failedCheckPlaces import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPlaces_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPlaces

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPlaces
    target = PlaceMonitorTarget()