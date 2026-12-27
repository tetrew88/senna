"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileComparisonEvents.bytesConfigFileEqualityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileEqualityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileEqualityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileEqualityChecked
    target = BytesConfigFileTarget()
