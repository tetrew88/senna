"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyPriorityChanged
    target = SecretKeyTarget()
