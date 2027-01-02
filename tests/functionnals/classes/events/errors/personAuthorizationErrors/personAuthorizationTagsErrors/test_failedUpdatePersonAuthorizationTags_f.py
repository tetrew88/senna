"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationTagsErrors.failedUpdatePersonAuthorizationTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonAuthorizationTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonAuthorizationTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonAuthorizationTags
    target = PersonAuthorizationTarget()
