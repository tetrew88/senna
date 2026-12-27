"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileUnlocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileUnlocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileUnlocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileUnlocked
    target = BytesConfigFileTarget()
