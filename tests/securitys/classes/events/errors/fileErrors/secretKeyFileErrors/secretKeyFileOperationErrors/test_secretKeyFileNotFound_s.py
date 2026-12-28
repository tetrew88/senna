"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileOperationErrors.secretKeyFileNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileNotFound
    target = SecretKeyFileTarget()
