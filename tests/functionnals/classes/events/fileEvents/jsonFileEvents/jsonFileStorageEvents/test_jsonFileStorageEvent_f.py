"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileStorageEvent
    target = JsonFileTarget()
