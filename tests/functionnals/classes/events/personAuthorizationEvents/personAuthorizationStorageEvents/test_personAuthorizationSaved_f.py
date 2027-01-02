"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationSaved
    target = PersonAuthorizationTarget()
