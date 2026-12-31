"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorMetadataErrors.failedUpdatePlaceMonitorIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePlaceMonitorIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePlaceMonitorIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePlaceMonitorIdentity
    target = PlaceMonitorTarget()