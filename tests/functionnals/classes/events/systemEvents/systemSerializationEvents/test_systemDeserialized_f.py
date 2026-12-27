"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemDeserialized
    target = SystemTarget()
