"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeTagsEvents.placeTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceTagAdded
    target = PlaceTarget()