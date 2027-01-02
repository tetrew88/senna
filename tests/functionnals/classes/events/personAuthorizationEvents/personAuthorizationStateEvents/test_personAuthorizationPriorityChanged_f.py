"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationPriorityChanged
    target = PersonAuthorizationTarget()
