"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStorageEvents.jsonConfigFileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileStorageEvent
    target = JsonConfigFileTarget()
