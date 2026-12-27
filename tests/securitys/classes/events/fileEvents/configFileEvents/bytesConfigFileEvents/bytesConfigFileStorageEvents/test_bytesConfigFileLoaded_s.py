"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileLoaded
    target = BytesConfigFileTarget()
