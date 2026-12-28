"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAccessErrors.invalidSecretKeyFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidSecretKeyFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidSecretKeyFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidSecretKeyFile
    target = SecretKeyFileTarget()
