"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessSerializationEvents.sennaProcessSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessSerializationEvent
    target = SennaProcessTarget()
