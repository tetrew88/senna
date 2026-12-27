"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileExpired
    target = BytesConfigFileTarget()
