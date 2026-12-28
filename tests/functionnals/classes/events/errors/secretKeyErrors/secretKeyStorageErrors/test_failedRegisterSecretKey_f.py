"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.failedRegisterSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterSecretKey
    target = SecretKeyTarget()
