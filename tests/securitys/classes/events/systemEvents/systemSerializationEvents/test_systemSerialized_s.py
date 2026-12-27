"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemSerialized
    target = SystemTarget()
