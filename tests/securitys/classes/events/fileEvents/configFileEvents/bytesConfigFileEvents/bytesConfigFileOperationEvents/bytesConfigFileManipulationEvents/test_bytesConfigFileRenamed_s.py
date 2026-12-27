"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileRenamed import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileRenamed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileRenamed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileRenamed
    target = BytesConfigFileTarget()
