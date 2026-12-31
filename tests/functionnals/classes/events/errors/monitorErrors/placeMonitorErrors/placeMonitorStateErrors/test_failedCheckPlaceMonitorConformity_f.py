"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedCheckPlaceMonitorConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPlaceMonitorConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPlaceMonitorConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPlaceMonitorConformity
    target = PlaceMonitorTarget()