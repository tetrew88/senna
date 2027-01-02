"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userPersonChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_userPersonChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserPersonChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserPersonChanged
    target = UserTarget()
