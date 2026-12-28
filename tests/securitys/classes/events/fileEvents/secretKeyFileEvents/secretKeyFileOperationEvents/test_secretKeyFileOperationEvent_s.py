"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileOperationEvent
    target = SecretKeyFileTarget()
