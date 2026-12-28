"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.secretKeyFileExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileExpiredError
    target = SecretKeyFileTarget()
