"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightSourceNameUpdated
    target = UserRightTarget()
