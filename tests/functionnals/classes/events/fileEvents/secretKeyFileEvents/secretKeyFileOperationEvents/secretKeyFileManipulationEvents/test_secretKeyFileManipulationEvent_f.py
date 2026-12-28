"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileOperationEvents.secretKeyFileManipulationEvents.secretKeyFileManipulationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_secretKeyFileManipulationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SecretKeyFileManipulationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SecretKeyFileManipulationEvent
    target = SecretKeyFileTarget()
