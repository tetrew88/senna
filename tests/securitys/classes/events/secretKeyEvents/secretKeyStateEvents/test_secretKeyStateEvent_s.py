"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyStateEvent
    target = SecretKeyTarget()
