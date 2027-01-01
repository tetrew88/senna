"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightTagsEvents.userRightTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightTagsUpdated
    target = UserRightTarget()
