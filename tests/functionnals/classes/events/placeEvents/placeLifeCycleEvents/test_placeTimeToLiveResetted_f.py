"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeLifeCycleEvents.placeTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceTimeToLiveResetted
    target = PlaceTarget()