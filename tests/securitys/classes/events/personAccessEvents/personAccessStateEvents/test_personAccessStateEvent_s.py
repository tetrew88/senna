"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessStateEvent
    target = PersonAccessTarget()
