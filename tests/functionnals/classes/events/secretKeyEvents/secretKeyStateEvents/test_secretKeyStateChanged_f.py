"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyStateChanged
    target = SecretKeyTarget()
