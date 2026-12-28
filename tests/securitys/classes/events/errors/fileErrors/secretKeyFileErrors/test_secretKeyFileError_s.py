"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileError
    target = SecretKeyFileTarget()
