"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.failedCheckPlaceConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPlaceConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPlaceConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPlaceConformity
    target = PlaceTarget()