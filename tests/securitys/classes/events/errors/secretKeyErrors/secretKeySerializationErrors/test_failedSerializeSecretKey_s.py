"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeySerializationErrors.failedSerializeSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeSecretKey
    target = SecretKeyTarget()
