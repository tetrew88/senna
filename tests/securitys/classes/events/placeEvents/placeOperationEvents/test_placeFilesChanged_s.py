"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeFilesChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeFilesChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceFilesChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceFilesChanged
    target = PlaceTarget()