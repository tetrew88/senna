"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busMetadataEvents.busExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_busExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusExtraDataUpdated
    target = BusTarget()
