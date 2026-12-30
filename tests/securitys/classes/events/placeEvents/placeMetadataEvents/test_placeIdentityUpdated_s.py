"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceIdentityUpdated
    target = PlaceTarget()