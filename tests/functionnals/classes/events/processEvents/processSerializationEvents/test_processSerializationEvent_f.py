"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processSerializationEvents.processSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessSerializationEvent
    target = ProcessTarget()
