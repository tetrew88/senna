"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceRegistered
    target = PlaceTarget()