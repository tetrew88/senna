"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationStateChanged
    target = PersonAuthorizationTarget()
