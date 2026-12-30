"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceCreated
    target = PlaceTarget()