"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceModificationDenied
    target = PlaceTarget()