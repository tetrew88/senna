"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedDisableSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableSecretKey
    target = SecretKeyTarget()
