"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightIdentityUpdated
    target = UserRightTarget()
