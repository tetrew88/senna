"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedCreateSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateSecretKey
    target = SecretKeyTarget()
