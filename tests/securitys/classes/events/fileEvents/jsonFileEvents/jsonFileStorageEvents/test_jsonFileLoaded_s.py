"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileLoaded
    target = JsonFileTarget()
