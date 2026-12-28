"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modStorageEvents.modStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModStorageEvent
    target = ModTarget()
