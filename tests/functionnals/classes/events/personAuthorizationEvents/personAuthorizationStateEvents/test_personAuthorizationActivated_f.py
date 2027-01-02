"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationActivated
    target = PersonAuthorizationTarget()
