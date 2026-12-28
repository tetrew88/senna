"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedActivateSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateSecretKey
    target = SecretKeyTarget()
