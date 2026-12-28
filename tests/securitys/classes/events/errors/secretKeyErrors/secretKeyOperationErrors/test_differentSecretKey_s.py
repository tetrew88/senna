"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyOperationErrors.differentSecretKey import *
from tests.commons.commonTargetEventTests_s import *

class Test_differentSecretKey_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DifferentSecretKey

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DifferentSecretKey
    target = SecretKeyTarget()
