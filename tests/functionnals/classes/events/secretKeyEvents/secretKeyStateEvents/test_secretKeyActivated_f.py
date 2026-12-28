"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyActivated
    target = SecretKeyTarget()
