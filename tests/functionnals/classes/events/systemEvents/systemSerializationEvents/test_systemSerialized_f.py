"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemSerializationEvents.systemSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemSerialized
    target = SystemTarget()
