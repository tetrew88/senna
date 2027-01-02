"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationExpired
    target = PersonAuthorizationTarget()
