"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeySerializationEvents.secretKeySerializationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeySerializationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeySerializationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeySerializationEvent
    target = SecretKeyTarget()
