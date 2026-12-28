"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileSerializationEvents.secretKeyFileDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileDeserialized
    target = SecretKeyFileTarget()
