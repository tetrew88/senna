"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyNotConform
    target = SecretKeyTarget()
