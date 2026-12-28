"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyDisabled
    target = SecretKeyTarget()
