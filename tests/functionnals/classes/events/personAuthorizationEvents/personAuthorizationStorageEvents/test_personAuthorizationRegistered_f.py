"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationRegistered
    target = PersonAuthorizationTarget()
