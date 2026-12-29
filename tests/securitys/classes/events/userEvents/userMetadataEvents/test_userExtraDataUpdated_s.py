"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserExtraDataUpdated
    target = UserTarget()
