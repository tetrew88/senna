"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileCompletenessChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileCompletenessChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileCompletenessChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileCompletenessChecked
    target = BytesConfigFileTarget()
