"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeTagsEvents.placeTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceTagRemoved
    target = PlaceTarget()