"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyEvent
    target = SecretKeyTarget()
