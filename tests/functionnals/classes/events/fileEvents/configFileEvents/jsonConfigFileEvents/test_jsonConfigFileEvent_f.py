"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileEvent
    target = JsonConfigFileTarget()
