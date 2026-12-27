"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processSerializationEvents.processSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_processSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessSerialized
    target = ProcessTarget()
