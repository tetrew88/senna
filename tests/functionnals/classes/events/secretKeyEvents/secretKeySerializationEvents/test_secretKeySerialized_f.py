"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeySerializationEvents.secretKeySerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeySerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeySerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeySerialized
    target = SecretKeyTarget()
