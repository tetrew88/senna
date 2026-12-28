"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStateEvents.secretKeyStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyStateEvent
    target = SecretKeyTarget()
