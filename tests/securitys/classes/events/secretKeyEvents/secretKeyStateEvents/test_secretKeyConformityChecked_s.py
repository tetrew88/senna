"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyConformityChecked
    target = SecretKeyTarget()
