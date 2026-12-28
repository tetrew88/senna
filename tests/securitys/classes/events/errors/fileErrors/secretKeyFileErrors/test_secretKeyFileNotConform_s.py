"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileNotConform
    target = SecretKeyFileTarget()
