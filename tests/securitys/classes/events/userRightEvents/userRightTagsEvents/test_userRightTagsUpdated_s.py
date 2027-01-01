"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightTagsEvents.userRightTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightTagsUpdated
    target = UserRightTarget()
