"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationAccessEvents.personAuthorizationInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationInspected
    target = PersonAuthorizationTarget()
