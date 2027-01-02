"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personAccessEvents.personAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessEvent
    target = PersonTarget()
