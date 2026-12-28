"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileStorageEvent
    target = SecretKeyFileTarget()
