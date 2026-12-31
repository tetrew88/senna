"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorTagsErrors.failedRemovePlaceMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemovePlaceMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemovePlaceMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemovePlaceMonitorTag
    target = PlaceMonitorTarget()