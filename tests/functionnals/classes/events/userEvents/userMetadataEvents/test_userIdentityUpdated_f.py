"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserIdentityUpdated
    target = UserTarget()
