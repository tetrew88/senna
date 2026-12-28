"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeySerializationErrors.failedSerializeSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeSecretKey
    target = SecretKeyTarget()
