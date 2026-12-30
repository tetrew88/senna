"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeTagsEvents.placeTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceTagAdded
    target = PlaceTarget()