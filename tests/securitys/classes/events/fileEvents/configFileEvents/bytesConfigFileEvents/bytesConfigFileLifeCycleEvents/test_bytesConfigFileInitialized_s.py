"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileInitialized
    target = BytesConfigFileTarget()
