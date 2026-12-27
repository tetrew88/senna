"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileComparisonEvents.bytesConfigFileComparisonEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileComparisonEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileComparisonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileComparisonEvent
    target = BytesConfigFileTarget()
