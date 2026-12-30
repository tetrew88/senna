"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeMetadataErrors.failedUpdatePlaceIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePlaceIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePlaceIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePlaceIdentity
    target = PlaceTarget()