"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileAccessEvent
    target = BytesConfigFileTarget()
