"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.secretKeyFileStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileStorageError
    target = SecretKeyFileTarget()
