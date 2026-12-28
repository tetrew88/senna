"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyAccessEvents.secretKeyInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyInspected
    target = SecretKeyTarget()
