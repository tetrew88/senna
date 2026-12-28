"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStorageErrors.secretKeyStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyStorageError
    target = SecretKeyTarget()
