"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeySerializationEvents.secretKeySerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeySerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeySerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeySerialized
    target = SecretKeyTarget()
