"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modSerializationEvents.modDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_modDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModDeserialized
    target = ModTarget()
