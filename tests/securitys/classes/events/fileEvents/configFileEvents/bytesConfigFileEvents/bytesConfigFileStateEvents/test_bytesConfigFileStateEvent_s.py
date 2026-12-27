"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileStateEvent
    target = BytesConfigFileTarget()
