"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedChangeSecretKeyFileState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeSecretKeyFileState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeSecretKeyFileState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeSecretKeyFileState
    target = SecretKeyFileTarget()
