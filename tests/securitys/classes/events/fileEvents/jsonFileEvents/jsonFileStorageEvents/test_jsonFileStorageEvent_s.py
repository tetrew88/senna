"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileStorageEvent
    target = JsonFileTarget()
