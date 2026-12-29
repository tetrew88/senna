"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userMetadataEvents.userSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_userSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserSourceNameUpdated
    target = UserTarget()
