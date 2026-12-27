"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileLifeCycleEvent
    target = JsonFileTarget()
