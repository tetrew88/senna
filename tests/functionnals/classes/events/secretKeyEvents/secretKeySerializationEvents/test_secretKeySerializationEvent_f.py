"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeySerializationEvents.secretKeySerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeySerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeySerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeySerializationEvent
    target = SecretKeyTarget()
