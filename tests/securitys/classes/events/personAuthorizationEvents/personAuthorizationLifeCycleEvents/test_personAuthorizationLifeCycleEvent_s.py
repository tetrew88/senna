"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationLifeCycleEvent
    target = PersonAuthorizationTarget()
