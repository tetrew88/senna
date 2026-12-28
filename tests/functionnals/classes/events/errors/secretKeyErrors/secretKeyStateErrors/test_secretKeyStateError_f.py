"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyStateError
    target = SecretKeyTarget()
