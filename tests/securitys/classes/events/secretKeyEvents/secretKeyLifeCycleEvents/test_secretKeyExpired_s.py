"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyExpired
    target = SecretKeyTarget()
