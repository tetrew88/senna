"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedLockSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockSecretKey
    target = SecretKeyTarget()
