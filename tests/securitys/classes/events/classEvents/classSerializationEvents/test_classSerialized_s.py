"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_classSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassSerialized
    target = MainClassTarget()
