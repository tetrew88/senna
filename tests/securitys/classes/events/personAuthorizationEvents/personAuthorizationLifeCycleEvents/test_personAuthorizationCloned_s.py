"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationCloned
    target = PersonAuthorizationTarget()
