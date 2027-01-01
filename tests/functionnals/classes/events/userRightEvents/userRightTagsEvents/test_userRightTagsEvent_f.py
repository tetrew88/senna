"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightTagsEvents.userRightTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightTagsEvent
    target = UserRightTarget()
