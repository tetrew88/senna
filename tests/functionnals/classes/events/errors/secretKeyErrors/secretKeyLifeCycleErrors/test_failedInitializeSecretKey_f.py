"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedInitializeSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeSecretKey
    target = SecretKeyTarget()
