"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.failedRegisterSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterSecretKey
    target = SecretKeyTarget()
