"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyActivated
    target = SecretKeyTarget()
