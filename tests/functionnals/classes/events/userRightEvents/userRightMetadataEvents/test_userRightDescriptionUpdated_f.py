"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightDescriptionUpdated
    target = UserRightTarget()
