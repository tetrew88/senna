"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyLockedError
    target = SecretKeyTarget()
