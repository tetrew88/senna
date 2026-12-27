"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileMoved
    target = JsonFileTarget()
