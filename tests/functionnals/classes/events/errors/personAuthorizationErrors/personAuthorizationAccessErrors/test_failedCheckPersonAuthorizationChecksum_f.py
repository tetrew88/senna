"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.failedCheckPersonAuthorizationChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonAuthorizationChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonAuthorizationChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonAuthorizationChecksum
    target = PersonAuthorizationTarget()
