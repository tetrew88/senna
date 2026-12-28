"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.failedChangeSecretKeyState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSecretKeyState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSecretKeyState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSecretKeyState
    target = SecretKeyTarget()
