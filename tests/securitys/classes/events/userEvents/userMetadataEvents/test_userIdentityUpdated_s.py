"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserIdentityUpdated
    target = UserTarget()
