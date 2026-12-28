"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileAccessEvents.secretKeyFileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileAccessEvent
    target = SecretKeyFileTarget()
