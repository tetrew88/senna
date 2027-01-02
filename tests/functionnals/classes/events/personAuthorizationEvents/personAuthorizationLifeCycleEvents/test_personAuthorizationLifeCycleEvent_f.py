"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationLifeCycleEvent
    target = PersonAuthorizationTarget()
