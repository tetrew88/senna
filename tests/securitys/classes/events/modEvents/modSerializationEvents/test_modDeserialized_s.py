"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modSerializationEvents.modDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_modDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModDeserialized
    target = ModTarget()
