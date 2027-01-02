"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationLifeCycleErrors.failedClonePersonAuthorization import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedClonePersonAuthorization_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedClonePersonAuthorization

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedClonePersonAuthorization
    target = PersonAuthorizationTarget()
