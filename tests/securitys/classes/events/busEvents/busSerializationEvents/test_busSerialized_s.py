"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busSerializationEvents.busSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_busSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusSerialized
    target = BusTarget()
