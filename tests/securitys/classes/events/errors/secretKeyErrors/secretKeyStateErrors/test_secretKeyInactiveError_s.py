"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyInactiveError
    target = SecretKeyTarget()
