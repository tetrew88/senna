"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classSerializationEvents.classSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_classSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassSerialized
    target = MainClassTarget()
