"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationOperationEvents.personAuthorizationOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationOperationEvent
    target = PersonAuthorizationTarget()
