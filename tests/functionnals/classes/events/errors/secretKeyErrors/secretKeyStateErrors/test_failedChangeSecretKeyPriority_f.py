"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedChangeSecretKeyPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSecretKeyPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSecretKeyPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSecretKeyPriority
    target = SecretKeyTarget()
