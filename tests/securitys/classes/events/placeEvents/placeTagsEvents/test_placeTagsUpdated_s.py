"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeTagsEvents.placeTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceTagsUpdated
    target = PlaceTarget()