"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileOperationEvents.jsonConfigFileOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileOperationEvent
    target = JsonConfigFileTarget()
