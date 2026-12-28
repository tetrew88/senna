"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyInactiveError
    target = SecretKeyTarget()
