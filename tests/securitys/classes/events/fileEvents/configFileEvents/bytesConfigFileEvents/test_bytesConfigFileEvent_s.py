"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileEvent
    target = BytesConfigFileTarget()
