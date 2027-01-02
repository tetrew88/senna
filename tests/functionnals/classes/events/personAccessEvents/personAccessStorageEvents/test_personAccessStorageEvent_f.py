"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStorageEvents.personAccessStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessStorageEvent
    target = PersonAccessTarget()
