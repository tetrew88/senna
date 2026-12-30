"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.failedUpdatePlaceIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePlaceIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePlaceIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePlaceIdentity
    target = PlaceTarget()