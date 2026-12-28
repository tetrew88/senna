"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyOperationErrors.secretKeyNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyNotFound
    target = SecretKeyTarget()
