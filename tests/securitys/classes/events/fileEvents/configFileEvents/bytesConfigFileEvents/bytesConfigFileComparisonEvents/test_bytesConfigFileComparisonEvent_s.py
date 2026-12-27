"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileComparisonEvents.bytesConfigFileComparisonEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileComparisonEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileComparisonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileComparisonEvent
    target = BytesConfigFileTarget()
