"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileSaved
    target = BytesConfigFileTarget()
