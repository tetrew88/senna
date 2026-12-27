"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileWriteEvents.jsonConfigFileWriteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileWriteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileWriteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileWriteEvent
    target = JsonConfigFileTarget()
