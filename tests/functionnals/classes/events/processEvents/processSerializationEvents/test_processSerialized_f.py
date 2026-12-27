"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processSerializationEvents.processSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_processSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessSerialized
    target = ProcessTarget()
