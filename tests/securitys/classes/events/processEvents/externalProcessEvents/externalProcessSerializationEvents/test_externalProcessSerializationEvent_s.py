"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessSerializationEvents.externalProcessSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessSerializationEvent
    target = ExternalProcessTarget()
