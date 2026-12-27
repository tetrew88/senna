"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileLifeCycleEvents.jsonConfigFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileLifeCycleEvent
    target = JsonConfigFileTarget()
