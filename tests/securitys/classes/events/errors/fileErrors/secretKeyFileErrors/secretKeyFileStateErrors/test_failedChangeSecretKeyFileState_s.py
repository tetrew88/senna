"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedChangeSecretKeyFileState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSecretKeyFileState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSecretKeyFileState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSecretKeyFileState
    target = SecretKeyFileTarget()
