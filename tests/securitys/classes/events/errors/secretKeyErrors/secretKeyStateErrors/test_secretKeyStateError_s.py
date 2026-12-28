"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyStateError
    target = SecretKeyTarget()
