"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeStateErrors.placeReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceReadOnlyError
    target = PlaceTarget()