"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyEvent
    target = SecretKeyTarget()
