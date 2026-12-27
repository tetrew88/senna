"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileDeleted
    target = JsonConfigFileTarget()
