"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileAttributeNotConform
    target = SecretKeyFileTarget()
