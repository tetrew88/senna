"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modSerializationEvents.modSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_modSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModSerialized
    target = ModTarget()
