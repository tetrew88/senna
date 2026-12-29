"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserDescriptionUpdated
    target = UserTarget()
