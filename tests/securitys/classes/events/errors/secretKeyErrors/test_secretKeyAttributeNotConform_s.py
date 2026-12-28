"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyAttributeNotConform
    target = SecretKeyTarget()
