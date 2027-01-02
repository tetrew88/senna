"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessSerializationEvents.personAccessSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessSerializationEvent
    target = PersonAccessTarget()
