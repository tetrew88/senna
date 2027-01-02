"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationUpdated
    target = PersonAuthorizationTarget()
