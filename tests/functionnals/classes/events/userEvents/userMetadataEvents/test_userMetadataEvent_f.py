"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMetadataEvent
    target = UserTarget()
