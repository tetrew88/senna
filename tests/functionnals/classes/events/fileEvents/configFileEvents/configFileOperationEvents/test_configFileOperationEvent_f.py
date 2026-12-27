"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.configFileOperationEvents.configFileOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_configFileOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ConfigFileOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ConfigFileOperationEvent
    target = ConfigFileTarget()
