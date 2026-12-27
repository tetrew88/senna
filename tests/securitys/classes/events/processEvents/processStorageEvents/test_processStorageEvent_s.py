"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStorageEvents.processStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessStorageEvent
    target = ProcessTarget()
