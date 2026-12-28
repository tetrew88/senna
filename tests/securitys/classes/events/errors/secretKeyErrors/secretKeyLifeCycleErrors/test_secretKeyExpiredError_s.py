"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.secretKeyExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyExpiredError
    target = SecretKeyTarget()
