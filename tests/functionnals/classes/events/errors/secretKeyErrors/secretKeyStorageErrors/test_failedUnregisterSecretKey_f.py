"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.failedUnregisterSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterSecretKey
    target = SecretKeyTarget()
