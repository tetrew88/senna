"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyAccessEvents.secretKeyAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyAccessEvent
    target = SecretKeyTarget()
