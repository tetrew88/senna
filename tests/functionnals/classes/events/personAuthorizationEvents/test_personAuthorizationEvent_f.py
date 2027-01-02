"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationEvent
    target = PersonAuthorizationTarget()
