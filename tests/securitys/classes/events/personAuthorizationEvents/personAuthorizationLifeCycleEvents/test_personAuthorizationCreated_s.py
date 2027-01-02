"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationCreated
    target = PersonAuthorizationTarget()
