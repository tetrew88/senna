"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyActiveError
    target = SecretKeyTarget()
