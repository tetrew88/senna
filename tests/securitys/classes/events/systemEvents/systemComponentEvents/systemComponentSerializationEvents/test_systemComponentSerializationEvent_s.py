"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentSerializationEvents.systemComponentSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentSerializationEvent
    target = SystemComponentTarget()
