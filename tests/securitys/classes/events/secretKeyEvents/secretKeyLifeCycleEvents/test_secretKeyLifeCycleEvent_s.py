"""extra import"""
import unittest

"""core imports"""
from classes.events.secretKeyEvents.secretKeyLifeCycleEvents.secretKeyLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_secretKeyLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SecretKeyLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SecretKeyLifeCycleEvent
    target = SecretKeyTarget()
