"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileMoved
    target = JsonConfigFileTarget()
