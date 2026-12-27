"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileDeleted
    target = JsonFileTarget()
