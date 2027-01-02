"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationMetadataErrors.failedUpdatePersonAuthorizationSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonAuthorizationSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonAuthorizationSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonAuthorizationSourceName
    target = PersonAuthorizationTarget()
