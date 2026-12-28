"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeySerializationErrors.failedDeserializeSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeSecretKey
    target = SecretKeyTarget()
