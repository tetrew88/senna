"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationDisabled
    target = PersonAuthorizationTarget()
