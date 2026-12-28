"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyOperationErrors.invalidSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidSecretKey
    target = SecretKeyTarget()
