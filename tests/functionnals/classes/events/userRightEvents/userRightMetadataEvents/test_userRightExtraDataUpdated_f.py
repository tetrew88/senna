"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightExtraDataUpdated
    target = UserRightTarget()
