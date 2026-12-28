"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeySerializationEvents.secretKeyDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyDeserialized
    target = SecretKeyTarget()
