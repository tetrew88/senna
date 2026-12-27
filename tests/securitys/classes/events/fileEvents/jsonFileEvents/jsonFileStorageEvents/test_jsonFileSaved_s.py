"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileSaved
    target = JsonFileTarget()
