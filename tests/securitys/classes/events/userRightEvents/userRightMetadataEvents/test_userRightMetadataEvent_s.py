"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightMetadataEvent
    target = UserRightTarget()
