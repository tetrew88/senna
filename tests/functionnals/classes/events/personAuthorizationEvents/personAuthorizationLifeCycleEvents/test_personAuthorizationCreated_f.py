"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationCreated
    target = PersonAuthorizationTarget()
