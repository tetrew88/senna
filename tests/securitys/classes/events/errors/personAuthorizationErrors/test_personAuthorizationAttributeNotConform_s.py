"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationAttributeNotConform
    target = PersonAuthorizationTarget()
