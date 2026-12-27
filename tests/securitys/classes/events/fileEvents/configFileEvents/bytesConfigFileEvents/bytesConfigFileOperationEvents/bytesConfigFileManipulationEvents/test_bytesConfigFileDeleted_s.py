"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileOperationEvents.bytesConfigFileManipulationEvents.bytesConfigFileDeleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileDeleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileDeleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileDeleted
    target = BytesConfigFileTarget()
