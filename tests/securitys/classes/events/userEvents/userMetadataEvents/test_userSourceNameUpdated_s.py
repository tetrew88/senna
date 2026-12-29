"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_userSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserSourceNameUpdated
    target = UserTarget()
