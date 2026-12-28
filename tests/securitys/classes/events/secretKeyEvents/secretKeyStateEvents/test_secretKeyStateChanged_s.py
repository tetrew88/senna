"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyStateChanged
    target = SecretKeyTarget()
