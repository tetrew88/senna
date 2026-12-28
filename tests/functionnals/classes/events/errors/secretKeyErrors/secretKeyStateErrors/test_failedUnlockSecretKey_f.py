"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedUnlockSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockSecretKey
    target = SecretKeyTarget()
