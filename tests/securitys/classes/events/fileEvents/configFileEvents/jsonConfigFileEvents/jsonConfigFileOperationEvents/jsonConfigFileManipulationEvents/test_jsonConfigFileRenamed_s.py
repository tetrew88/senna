"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileRenamed
    target = JsonConfigFileTarget()
