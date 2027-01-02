"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationAttributeNotConform
    target = PersonAuthorizationTarget()
