"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeySerializationEvents.secretKeyDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyDeserialized
    target = SecretKeyTarget()
