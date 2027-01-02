"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStorageEvents.personAuthorizationUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationUnregistered
    target = PersonAuthorizationTarget()
