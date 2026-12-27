"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileEvent
    target = BytesConfigFileTarget()
