"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyLocked
    target = SecretKeyTarget()
