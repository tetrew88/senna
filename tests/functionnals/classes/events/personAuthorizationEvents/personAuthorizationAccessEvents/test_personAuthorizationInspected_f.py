"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationAccessEvents.personAuthorizationInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationInspected
    target = PersonAuthorizationTarget()
