"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileLifeCycleEvents.bytesConfigFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileLifeCycleEvent
    target = BytesConfigFileTarget()
