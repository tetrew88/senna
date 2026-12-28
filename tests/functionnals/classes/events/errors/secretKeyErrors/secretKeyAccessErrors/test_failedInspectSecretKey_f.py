"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.failedInspectSecretKey import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectSecretKey_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectSecretKey

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectSecretKey
    target = SecretKeyTarget()
