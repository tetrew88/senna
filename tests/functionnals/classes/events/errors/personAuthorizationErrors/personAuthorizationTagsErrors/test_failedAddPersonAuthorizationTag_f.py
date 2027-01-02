"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationTagsErrors.failedAddPersonAuthorizationTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddPersonAuthorizationTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddPersonAuthorizationTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddPersonAuthorizationTag
    target = PersonAuthorizationTarget()
