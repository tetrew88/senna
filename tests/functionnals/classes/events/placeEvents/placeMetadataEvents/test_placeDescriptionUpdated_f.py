"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceDescriptionUpdated
    target = PlaceTarget()