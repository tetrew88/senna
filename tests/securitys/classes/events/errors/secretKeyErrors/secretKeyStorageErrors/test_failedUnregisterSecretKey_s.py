"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.failedUnregisterSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterSecretKey
    target = SecretKeyTarget()
