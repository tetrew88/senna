"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personOperationEvents.personOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonOperationEvent
    target = PersonTarget()
