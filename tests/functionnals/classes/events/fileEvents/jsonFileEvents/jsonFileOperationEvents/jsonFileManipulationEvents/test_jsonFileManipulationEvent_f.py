"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileManipulationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileManipulationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileManipulationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileManipulationEvent
    target = JsonFileTarget()
