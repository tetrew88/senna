"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeAccessEvents.placeChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceChecksumVerified
    target = PlaceTarget()