"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyOperationEvents.secretKeyOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyOperationEvent
    target = SecretKeyTarget()
