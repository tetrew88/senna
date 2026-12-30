"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceAttributeNotConform
    target = PlaceTarget()