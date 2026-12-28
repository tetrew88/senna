"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStateEvents.secretKeyFileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileStateEvent
    target = SecretKeyFileTarget()
