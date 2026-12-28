"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileSerializationEvents.secretKeyFileSerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileSerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileSerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileSerializationEvent
    target = SecretKeyFileTarget()
