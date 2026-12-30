"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeUnreachable import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeUnreachable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceUnreachable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceUnreachable
    target = PlaceTarget()