"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceNotConform
    target = PlaceTarget()