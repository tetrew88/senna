"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationStateEvent
    target = PersonAuthorizationTarget()
