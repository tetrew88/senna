"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileStateChanged
    target = BytesConfigFileTarget()
