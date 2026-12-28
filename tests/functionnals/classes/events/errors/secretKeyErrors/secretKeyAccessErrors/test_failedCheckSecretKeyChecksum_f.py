"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.failedCheckSecretKeyChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckSecretKeyChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckSecretKeyChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckSecretKeyChecksum
    target = SecretKeyTarget()
