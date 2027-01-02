"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationMetadataErrors.failedUpdatePersonAuthorizationExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonAuthorizationExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonAuthorizationExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonAuthorizationExtraData
    target = PersonAuthorizationTarget()
