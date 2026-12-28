"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyStorageEvents.secretKeyStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyStorageEvent
    target = SecretKeyTarget()
