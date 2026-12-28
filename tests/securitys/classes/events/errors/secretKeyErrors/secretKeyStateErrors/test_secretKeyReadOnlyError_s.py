"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyReadOnlyError
    target = SecretKeyTarget()
