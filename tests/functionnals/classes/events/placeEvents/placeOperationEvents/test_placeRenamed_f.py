"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeOperationEvents.placeRenamed import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeRenamed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceRenamed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceRenamed
    target = PlaceTarget()