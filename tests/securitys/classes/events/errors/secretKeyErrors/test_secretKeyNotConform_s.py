"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyNotConform
    target = SecretKeyTarget()
