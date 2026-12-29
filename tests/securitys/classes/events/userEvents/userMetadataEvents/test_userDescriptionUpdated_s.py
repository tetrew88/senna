"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserDescriptionUpdated
    target = UserTarget()
