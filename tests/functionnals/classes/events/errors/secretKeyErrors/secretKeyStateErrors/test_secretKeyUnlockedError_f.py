"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyUnlockedError
    target = SecretKeyTarget()
