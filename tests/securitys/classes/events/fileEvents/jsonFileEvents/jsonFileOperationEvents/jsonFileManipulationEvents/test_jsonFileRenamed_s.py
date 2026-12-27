"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileRenamed
    target = JsonFileTarget()
