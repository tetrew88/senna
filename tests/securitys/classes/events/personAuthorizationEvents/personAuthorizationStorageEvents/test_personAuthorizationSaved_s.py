"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationSaved
    target = PersonAuthorizationTarget()
