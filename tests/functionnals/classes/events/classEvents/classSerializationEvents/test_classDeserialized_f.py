"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_classDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassDeserialized
    target = MainClassTarget()
