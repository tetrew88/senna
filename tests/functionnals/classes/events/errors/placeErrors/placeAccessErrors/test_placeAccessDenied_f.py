"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.placeAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceAccessDenied
    target = PlaceTarget()