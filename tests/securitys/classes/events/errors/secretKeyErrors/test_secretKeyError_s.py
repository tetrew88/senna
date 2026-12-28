"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyError
    target = SecretKeyTarget()
