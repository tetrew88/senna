"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileStorageErrors.secretKeyFileStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileStorageError
    target = SecretKeyFileTarget()
