"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileUnregistered
    target = BytesConfigFileTarget()
