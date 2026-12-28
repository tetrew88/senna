"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.failedLoadSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadSecretKey
    target = SecretKeyTarget()
