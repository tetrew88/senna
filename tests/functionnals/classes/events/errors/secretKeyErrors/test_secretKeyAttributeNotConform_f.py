"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyAttributeNotConform
    target = SecretKeyTarget()
