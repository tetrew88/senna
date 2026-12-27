"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileRegistered
    target = JsonFileTarget()
