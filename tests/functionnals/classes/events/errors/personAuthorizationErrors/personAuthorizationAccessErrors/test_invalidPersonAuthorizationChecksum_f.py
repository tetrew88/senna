"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAuthorizationErrors.personAuthorizationAccessErrors.invalidPersonAuthorizationChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidPersonAuthorizationChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidPersonAuthorizationChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidPersonAuthorizationChecksum
    target = PersonAuthorizationTarget()
