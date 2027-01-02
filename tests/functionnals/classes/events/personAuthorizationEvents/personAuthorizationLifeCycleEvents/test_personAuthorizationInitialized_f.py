"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationInitialized
    target = PersonAuthorizationTarget()
