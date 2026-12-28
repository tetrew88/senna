"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.failedCheckSecretKeyFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSecretKeyFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSecretKeyFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSecretKeyFileChecksum
    target = SecretKeyFileTarget()
