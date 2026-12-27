"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processSerializationEvents.processDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_processDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessDeserialized
    target = ProcessTarget()
