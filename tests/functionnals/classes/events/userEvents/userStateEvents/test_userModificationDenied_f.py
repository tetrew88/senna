"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userStateEvents.userModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_userModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserModificationDenied
    target = UserTarget()
