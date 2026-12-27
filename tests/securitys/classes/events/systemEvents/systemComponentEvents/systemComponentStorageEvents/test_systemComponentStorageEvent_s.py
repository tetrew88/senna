"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentStorageEvents.systemComponentStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentStorageEvent
    target = SystemComponentTarget()
