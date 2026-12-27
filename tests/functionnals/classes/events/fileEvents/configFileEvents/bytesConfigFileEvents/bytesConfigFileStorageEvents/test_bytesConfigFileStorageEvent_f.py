"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.bytesConfigFileEvents.bytesConfigFileStorageEvents.bytesConfigFileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_bytesConfigFileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the BytesConfigFileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = BytesConfigFileStorageEvent
    target = BytesConfigFileTarget()
