"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyAccessEvents.secretKeyInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyInspected
    target = SecretKeyTarget()
