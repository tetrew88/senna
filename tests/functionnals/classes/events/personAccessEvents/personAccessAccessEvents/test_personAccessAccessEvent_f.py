"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessAccessEvents.personAccessAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessAccessEvent
    target = PersonAccessTarget()
