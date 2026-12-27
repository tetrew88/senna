"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileUnregistered
    target = JsonFileTarget()
