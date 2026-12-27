"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStateEvents.bytesConfigFileStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileStateEvent
    target = BytesConfigFileTarget()
