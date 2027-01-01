"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightTagsEvents.userRightTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightTagsEvent
    target = UserRightTarget()
