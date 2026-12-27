"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileRegistered
    target = BytesConfigFileTarget()
