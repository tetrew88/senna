"""extra import"""
import unittest

"""core imports"""
from classes.events.userRightEvents.userRightMetadataEvents.userRightSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userRightSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserRightSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserRightSourceNameUpdated
    target = UserRightTarget()
