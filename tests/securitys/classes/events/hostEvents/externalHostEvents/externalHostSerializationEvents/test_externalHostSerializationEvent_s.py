"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostSerializationEvents.externalHostSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostSerializationEvent
    target = ExternalHostTarget()
