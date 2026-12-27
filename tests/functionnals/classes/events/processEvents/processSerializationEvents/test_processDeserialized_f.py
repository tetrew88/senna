"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processSerializationEvents.processDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_processDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessDeserialized
    target = ProcessTarget()
