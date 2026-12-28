"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedLockSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockSecretKey
    target = SecretKeyTarget()
