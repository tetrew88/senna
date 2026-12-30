"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeTagsEvents.placeTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceTagsEvent
    target = PlaceTarget()