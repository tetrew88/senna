"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.invalidSecretKeyFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidSecretKeyFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidSecretKeyFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidSecretKeyFileChecksum
    target = SecretKeyFileTarget()
