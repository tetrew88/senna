"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceRenamed
    target = PlaceTarget()