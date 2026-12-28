"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.secretKeyErrors.secretKeyStateErrors.secretKeyPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyPriorityError
    target = SecretKeyTarget()
