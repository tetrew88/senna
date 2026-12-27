"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileCopied
    target = BytesConfigFileTarget()
