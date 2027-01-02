"""extra import"""
import unittest

"""core imports"""
from classes.events.personAuthorizationEvents.personAuthorizationAccessEvents.personAuthorizationChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationChecksumVerified
    target = PersonAuthorizationTarget()
