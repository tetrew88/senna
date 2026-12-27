"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileMoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileMoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileMoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileMoved
    target = BytesConfigFileTarget()
