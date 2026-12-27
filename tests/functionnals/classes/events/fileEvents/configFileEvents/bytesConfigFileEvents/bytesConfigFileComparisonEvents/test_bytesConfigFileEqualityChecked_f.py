"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileComparisonEvents.bytesConfigFileEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileEqualityChecked
    target = BytesConfigFileTarget()
