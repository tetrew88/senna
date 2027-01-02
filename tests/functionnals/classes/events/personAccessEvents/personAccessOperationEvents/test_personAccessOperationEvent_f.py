"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessOperationEvents.personAccessOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessOperationEvent
    target = PersonAccessTarget()
