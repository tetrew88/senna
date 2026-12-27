"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileManipulationEvents.jsonConfigFileCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileCopied
    target = JsonConfigFileTarget()
