"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyConformityChecked
    target = SecretKeyTarget()
