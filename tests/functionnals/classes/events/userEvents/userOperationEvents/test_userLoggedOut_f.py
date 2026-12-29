"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userOperationEvents.userLoggedOut import *
from tests.commons.commonTargetEventTests_f import *

class Test_userLoggedOut_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserLoggedOut

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserLoggedOut
    target = UserTarget()
