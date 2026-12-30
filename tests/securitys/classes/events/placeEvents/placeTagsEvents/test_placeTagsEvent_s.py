"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeTagsEvents.placeTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceTagsEvent
    target = PlaceTarget()