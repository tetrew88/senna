"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileComparisonEvents.bytesConfigFileDiffChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileDiffChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileDiffChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileDiffChecked
    target = BytesConfigFileTarget()
