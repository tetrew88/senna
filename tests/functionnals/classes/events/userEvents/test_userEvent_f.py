"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_userEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserEvent
    target = UserTarget()
