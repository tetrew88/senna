"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_bytesConfigFileLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the BytesConfigFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = BytesConfigFileLifeCycleEvent
    target = BytesConfigFileTarget()
