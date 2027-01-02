"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationTagsErrors.personAuthorizationTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAuthorizationTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAuthorizationTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAuthorizationTagsError
    target = PersonAuthorizationTarget()
