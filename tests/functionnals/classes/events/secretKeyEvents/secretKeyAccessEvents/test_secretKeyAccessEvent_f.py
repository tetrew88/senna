"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyAccessEvents.secretKeyAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyAccessEvent
    target = SecretKeyTarget()
