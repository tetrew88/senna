"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorTagsErrors.failedAddPlaceMonitorTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddPlaceMonitorTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddPlaceMonitorTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddPlaceMonitorTag
    target = PlaceMonitorTarget()