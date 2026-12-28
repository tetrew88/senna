"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.invalidSecretKeyFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidSecretKeyFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidSecretKeyFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidSecretKeyFileChecksum
    target = SecretKeyFileTarget()
