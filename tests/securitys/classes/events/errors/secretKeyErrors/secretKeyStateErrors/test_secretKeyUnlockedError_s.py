"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyUnlockedError
    target = SecretKeyTarget()
