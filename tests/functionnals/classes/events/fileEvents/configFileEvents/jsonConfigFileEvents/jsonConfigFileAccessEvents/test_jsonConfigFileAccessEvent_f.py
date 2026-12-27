"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileAccessEvents.jsonConfigFileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileAccessEvent
    target = JsonConfigFileTarget()
