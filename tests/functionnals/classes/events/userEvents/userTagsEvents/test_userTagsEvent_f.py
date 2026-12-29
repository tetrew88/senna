"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userTagsEvents.userTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserTagsEvent
    target = UserTarget()
