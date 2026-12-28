"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.secretKeyStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyStorageError
    target = SecretKeyTarget()
