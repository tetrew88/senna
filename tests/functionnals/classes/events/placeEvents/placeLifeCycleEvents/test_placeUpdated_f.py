"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceUpdated
    target = PlaceTarget()