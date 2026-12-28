"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyActiveError
    target = SecretKeyTarget()
