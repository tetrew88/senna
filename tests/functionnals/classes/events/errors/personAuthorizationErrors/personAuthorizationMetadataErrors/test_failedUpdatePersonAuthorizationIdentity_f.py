"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationMetadataErrors.failedUpdatePersonAuthorizationIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonAuthorizationIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonAuthorizationIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonAuthorizationIdentity
    target = PersonAuthorizationTarget()
