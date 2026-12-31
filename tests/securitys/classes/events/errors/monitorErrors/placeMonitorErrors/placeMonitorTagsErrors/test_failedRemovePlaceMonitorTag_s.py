"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorTagsErrors.failedRemovePlaceMonitorTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemovePlaceMonitorTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemovePlaceMonitorTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemovePlaceMonitorTag
    target = PlaceMonitorTarget()