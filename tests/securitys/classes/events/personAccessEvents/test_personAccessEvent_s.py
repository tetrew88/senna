"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessEvent
    target = PersonAccessTarget()
