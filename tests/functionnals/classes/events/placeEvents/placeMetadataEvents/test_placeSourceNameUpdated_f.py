"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.placeMetadataEvents.placeSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_placeSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PlaceSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PlaceSourceNameUpdated
    target = PlaceTarget()