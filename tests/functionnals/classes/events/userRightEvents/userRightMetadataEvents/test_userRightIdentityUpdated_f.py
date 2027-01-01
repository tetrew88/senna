"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightIdentityUpdated
    target = UserRightTarget()
