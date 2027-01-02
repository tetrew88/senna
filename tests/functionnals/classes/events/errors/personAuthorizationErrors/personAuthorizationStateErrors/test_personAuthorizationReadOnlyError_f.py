"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationStateErrors.personAuthorizationReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationReadOnlyError
    target = PersonAuthorizationTarget()
