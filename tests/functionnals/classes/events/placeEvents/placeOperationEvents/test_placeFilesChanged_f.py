"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeFilesChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeFilesChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceFilesChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceFilesChanged
    target = PlaceTarget()