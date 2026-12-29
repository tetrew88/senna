"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMetadataEvent
    target = UserTarget()
