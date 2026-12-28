"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeySerializationErrors.failedDeserializeSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeSecretKey
    target = SecretKeyTarget()
