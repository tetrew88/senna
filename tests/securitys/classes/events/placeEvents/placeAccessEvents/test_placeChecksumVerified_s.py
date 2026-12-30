"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeAccessEvents.placeChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceChecksumVerified
    target = PlaceTarget()