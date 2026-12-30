"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceExtraDataUpdated
    target = PlaceTarget()