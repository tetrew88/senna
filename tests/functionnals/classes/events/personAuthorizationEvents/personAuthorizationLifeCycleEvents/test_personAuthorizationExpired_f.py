"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationExpired
    target = PersonAuthorizationTarget()
