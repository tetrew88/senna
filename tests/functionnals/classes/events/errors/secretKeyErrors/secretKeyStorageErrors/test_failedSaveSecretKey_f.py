"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.failedSaveSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveSecretKey
    target = SecretKeyTarget()
