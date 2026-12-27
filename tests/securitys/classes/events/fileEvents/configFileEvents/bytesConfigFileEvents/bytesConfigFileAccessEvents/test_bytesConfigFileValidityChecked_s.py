"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileValidityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileValidityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileValidityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileValidityChecked
    target = BytesConfigFileTarget()
