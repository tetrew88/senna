"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationTagsErrors.personAuthorizationTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAuthorizationTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAuthorizationTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAuthorizationTagsError
    target = PersonAuthorizationTarget()
