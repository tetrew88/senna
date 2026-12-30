"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceExtraDataUpdated
    target = PlaceTarget()