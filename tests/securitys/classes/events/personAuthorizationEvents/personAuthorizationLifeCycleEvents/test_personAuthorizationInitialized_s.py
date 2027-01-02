"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationInitialized
    target = PersonAuthorizationTarget()
