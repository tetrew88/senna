"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.failedCloneSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneSecretKey
    target = SecretKeyTarget()
