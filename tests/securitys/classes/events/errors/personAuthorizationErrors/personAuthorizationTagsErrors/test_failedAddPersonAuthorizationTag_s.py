"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationTagsErrors.failedAddPersonAuthorizationTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddPersonAuthorizationTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddPersonAuthorizationTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddPersonAuthorizationTag
    target = PersonAuthorizationTarget()
