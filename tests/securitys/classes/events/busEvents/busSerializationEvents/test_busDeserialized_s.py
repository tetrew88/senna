"""extra import"""
import unittest

"""core imports"""
from classes.events.busEvents.busSerializationEvents.busDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_busDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BusDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BusDeserialized
    target = BusTarget()
