"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationTagsErrors.failedUpdatePersonAuthorizationTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonAuthorizationTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonAuthorizationTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonAuthorizationTags
    target = PersonAuthorizationTarget()
