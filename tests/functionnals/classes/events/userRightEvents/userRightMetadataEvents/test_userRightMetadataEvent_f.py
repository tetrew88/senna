"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightMetadataEvent
    target = UserRightTarget()
