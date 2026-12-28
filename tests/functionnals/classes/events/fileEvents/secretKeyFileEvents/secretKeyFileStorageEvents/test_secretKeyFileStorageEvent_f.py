"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileStorageEvents.secretKeyFileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileStorageEvent
    target = SecretKeyFileTarget()
