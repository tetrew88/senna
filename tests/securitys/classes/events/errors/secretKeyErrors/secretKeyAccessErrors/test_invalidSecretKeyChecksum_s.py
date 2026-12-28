"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.invalidSecretKeyChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidSecretKeyChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidSecretKeyChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidSecretKeyChecksum
    target = SecretKeyTarget()
