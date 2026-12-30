"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeTagsEvents.placeTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceTagsUpdated
    target = PlaceTarget()