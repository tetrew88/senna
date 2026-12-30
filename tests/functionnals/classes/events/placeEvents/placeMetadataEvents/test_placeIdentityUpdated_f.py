"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceIdentityUpdated
    target = PlaceTarget()