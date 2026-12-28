"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAccessErrors.secretKeyAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyAccessError
    target = SecretKeyTarget()
