"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedDisableSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableSecretKey
    target = SecretKeyTarget()
