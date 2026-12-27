"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileAccessEvents.bytesConfigFileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileAccessEvent
    target = BytesConfigFileTarget()
