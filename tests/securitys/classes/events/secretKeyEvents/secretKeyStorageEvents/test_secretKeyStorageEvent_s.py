"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeyStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyStorageEvent
    target = SecretKeyTarget()
