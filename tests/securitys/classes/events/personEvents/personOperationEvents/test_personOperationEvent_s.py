"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personOperationEvents.personOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonOperationEvent
    target = PersonTarget()
