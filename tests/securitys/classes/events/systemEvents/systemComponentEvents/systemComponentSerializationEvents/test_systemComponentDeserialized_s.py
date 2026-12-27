"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentDeserialized
    target = SystemComponentTarget()
