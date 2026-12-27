"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFilePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFilePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFilePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFilePriorityChanged
    target = BytesConfigFileTarget()
