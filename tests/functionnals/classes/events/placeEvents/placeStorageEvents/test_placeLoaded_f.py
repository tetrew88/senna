"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStorageEvents.placeLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceLoaded
    target = PlaceTarget()