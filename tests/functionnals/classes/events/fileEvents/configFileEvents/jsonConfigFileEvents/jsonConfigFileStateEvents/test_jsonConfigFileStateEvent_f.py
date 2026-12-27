"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileStateEvents.jsonConfigFileStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileStateEvent
    target = JsonConfigFileTarget()
