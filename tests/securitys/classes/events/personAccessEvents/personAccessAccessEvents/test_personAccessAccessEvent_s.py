"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessAccessEvents.personAccessAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessAccessEvent
    target = PersonAccessTarget()
