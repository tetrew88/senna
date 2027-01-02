"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationLoaded
    target = PersonAuthorizationTarget()
