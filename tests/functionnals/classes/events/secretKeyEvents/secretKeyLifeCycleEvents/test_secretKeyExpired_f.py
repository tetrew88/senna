"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyExpired
    target = SecretKeyTarget()
