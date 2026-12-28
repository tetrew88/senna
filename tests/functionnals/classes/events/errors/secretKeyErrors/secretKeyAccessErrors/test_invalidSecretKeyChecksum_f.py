"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.invalidSecretKeyChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidSecretKeyChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidSecretKeyChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidSecretKeyChecksum
    target = SecretKeyTarget()
