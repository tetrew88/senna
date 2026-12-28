"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeySerializationErrors.secretKeySerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeySerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeySerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeySerializationError
    target = SecretKeyTarget()
