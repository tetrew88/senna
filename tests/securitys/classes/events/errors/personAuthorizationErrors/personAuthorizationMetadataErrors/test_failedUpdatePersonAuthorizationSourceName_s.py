"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationMetadataErrors.failedUpdatePersonAuthorizationSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonAuthorizationSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonAuthorizationSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonAuthorizationSourceName
    target = PersonAuthorizationTarget()
