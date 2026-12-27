"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileLocked
    target = JsonFileTarget()
