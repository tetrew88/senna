"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.invalidPersonAuthorizationChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidPersonAuthorizationChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidPersonAuthorizationChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidPersonAuthorizationChecksum
    target = PersonAuthorizationTarget()
