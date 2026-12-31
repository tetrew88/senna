"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedCheckPlaceMonitorConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPlaceMonitorConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPlaceMonitorConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPlaceMonitorConformity
    target = PlaceMonitorTarget()