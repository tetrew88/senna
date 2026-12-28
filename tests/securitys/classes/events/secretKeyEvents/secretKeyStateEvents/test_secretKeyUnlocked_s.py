"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyUnlocked
    target = SecretKeyTarget()
