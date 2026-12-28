"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedChangeSecretKeyState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSecretKeyState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSecretKeyState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSecretKeyState
    target = SecretKeyTarget()
