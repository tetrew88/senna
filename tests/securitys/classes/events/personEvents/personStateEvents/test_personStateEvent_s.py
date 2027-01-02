"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonStateEvent
    target = PersonTarget()
