"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.secretKeyFileErrors.secretKeyFileNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileNotConform
    target = SecretKeyFileTarget()
