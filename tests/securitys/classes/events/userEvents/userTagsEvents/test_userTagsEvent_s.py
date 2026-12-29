"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userTagsEvents.userTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserTagsEvent
    target = UserTarget()
