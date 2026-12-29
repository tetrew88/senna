"""extra import"""
import unittest

"""core imports"""
from classes.events.userEvents.userEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_userEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserEvent
    target = UserTarget()
