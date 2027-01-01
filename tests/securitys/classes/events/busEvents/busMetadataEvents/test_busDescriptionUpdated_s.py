"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_busDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusDescriptionUpdated
    target = BusTarget()
