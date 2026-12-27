"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFilePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFilePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFilePriorityChanged
    target = JsonFileTarget()
