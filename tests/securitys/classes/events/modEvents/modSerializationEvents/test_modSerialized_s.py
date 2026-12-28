"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modSerializationEvents.modSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_modSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModSerialized
    target = ModTarget()
