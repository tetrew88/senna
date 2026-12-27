"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileWriteEvents.configFileWriteEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileWriteEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileWriteEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileWriteEvent
    target = ConfigFileTarget()
