"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyLockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyLockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyLockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyLockedError
    target = SecretKeyTarget()
