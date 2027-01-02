"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessOperationEvents.personAccessOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessOperationEvent
    target = PersonAccessTarget()
