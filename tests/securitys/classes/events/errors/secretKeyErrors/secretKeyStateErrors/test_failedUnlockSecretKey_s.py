"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedUnlockSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockSecretKey
    target = SecretKeyTarget()
