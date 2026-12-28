"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedActivateSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateSecretKey
    target = SecretKeyTarget()
