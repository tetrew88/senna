"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileWriteEvents.secretKeyFileWriteEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileWriteEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileWriteEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileWriteEvent
    target = SecretKeyFileTarget()
