"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationLifeCycleEvents.personAuthorizationUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationUpdated
    target = PersonAuthorizationTarget()
