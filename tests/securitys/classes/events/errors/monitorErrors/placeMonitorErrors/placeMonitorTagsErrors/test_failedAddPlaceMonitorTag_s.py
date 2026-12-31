"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorTagsErrors.failedAddPlaceMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddPlaceMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddPlaceMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddPlaceMonitorTag
    target = PlaceMonitorTarget()