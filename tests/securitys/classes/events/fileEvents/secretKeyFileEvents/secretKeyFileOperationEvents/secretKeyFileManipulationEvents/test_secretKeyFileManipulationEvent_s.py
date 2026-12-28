"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileManipulationEvents.secretKeyFileManipulationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileManipulationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileManipulationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileManipulationEvent
    target = SecretKeyFileTarget()
