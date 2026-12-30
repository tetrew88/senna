"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeTagsEvents.placeTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceTagRemoved
    target = PlaceTarget()