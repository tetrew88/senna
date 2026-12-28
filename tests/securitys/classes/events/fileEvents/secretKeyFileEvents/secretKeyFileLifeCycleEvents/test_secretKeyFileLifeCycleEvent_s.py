"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.secretKeyFileEvents.secretKeyFileLifeCycleEvents.secretKeyFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyFileLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyFileLifeCycleEvent
    target = SecretKeyFileTarget()
