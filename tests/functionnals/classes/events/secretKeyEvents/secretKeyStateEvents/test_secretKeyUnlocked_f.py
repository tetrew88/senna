"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyUnlocked
    target = SecretKeyTarget()
