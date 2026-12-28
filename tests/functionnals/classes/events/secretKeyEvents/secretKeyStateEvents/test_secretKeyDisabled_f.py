"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyDisabled
    target = SecretKeyTarget()
