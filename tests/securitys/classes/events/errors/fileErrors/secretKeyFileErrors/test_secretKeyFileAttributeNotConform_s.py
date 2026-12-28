"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileAttributeNotConform
    target = SecretKeyFileTarget()
