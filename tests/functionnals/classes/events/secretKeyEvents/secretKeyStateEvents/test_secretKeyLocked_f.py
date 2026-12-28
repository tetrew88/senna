"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyLocked
    target = SecretKeyTarget()
