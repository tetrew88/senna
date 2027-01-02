"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personSerializationEvents.personSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonSerializationEvent
    target = PersonTarget()
