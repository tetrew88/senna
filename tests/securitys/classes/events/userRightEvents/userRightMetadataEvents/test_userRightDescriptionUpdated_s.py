"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userRightDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserRightDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserRightDescriptionUpdated
    target = UserRightTarget()
