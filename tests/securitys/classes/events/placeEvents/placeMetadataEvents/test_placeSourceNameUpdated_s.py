"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_placeSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PlaceSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PlaceSourceNameUpdated
    target = PlaceTarget()