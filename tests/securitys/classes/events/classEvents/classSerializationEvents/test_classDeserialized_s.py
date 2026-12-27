"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_classDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassDeserialized
    target = MainClassTarget()
