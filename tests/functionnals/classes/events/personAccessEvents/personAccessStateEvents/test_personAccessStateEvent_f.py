"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessStateEvent
    target = PersonAccessTarget()
