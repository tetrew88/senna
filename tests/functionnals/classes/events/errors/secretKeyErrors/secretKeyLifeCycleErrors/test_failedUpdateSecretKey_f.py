"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedUpdateSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSecretKey
    target = SecretKeyTarget()
