"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedCheckSecretKeyConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSecretKeyConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSecretKeyConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSecretKeyConformity
    target = SecretKeyTarget()
