"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationTagsErrors.failedRemovePersonAuthorizationTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemovePersonAuthorizationTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemovePersonAuthorizationTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemovePersonAuthorizationTag
    target = PersonAuthorizationTarget()
