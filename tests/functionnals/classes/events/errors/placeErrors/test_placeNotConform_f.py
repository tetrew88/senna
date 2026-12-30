"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceNotConform
    target = PlaceTarget()