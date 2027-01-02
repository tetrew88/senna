"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationOperationEvents.personAuthorizationChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationChanged
    target = PersonAuthorizationTarget()
