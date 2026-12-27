"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileLocked
    target = BytesConfigFileTarget()
