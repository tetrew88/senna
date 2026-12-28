"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStateErrors.failedChangeSecretKeyFilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeSecretKeyFilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeSecretKeyFilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeSecretKeyFilePriority
    target = SecretKeyFileTarget()
