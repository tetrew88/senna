"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationStateEvents.personAuthorizationModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationModificationDenied
    target = PersonAuthorizationTarget()
