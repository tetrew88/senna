"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyError
    target = SecretKeyTarget()
