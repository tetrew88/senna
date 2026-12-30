"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceUnregistered
    target = PlaceTarget()