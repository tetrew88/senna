"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyLifeCycleErrors.secretKeyExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyExpiredError
    target = SecretKeyTarget()
