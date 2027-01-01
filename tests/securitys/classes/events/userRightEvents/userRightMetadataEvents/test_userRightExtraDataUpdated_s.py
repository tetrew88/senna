"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightExtraDataUpdated
    target = UserRightTarget()
