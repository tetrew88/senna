"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationNotConform
    target = PersonAuthorizationTarget()
