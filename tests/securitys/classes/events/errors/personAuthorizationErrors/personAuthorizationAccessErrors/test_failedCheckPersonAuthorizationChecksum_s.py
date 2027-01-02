"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.failedCheckPersonAuthorizationChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonAuthorizationChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonAuthorizationChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonAuthorizationChecksum
    target = PersonAuthorizationTarget()
