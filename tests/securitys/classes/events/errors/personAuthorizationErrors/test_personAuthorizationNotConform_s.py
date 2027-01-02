"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationNotConform
    target = PersonAuthorizationTarget()
