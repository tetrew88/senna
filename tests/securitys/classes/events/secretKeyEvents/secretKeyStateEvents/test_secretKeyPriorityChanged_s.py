"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyPriorityChanged
    target = SecretKeyTarget()
