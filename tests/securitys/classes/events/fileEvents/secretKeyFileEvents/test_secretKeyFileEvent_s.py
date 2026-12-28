"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileEvent
    target = SecretKeyFileTarget()
