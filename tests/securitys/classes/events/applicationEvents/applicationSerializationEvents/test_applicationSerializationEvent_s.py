"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationSerializationEvents.applicationSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationSerializationEvent
    target = ApplicationTarget()
