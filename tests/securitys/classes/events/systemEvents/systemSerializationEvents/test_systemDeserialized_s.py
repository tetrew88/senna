"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemDeserialized
    target = SystemTarget()
