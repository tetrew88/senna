"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeStateEvents.placeModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceModificationDenied
    target = PlaceTarget()