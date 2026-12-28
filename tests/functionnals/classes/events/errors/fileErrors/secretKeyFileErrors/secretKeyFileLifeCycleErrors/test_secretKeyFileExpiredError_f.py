"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileLifeCycleErrors.secretKeyFileExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileExpiredError
    target = SecretKeyFileTarget()
