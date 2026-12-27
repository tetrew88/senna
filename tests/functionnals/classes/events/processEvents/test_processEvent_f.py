"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessEvent
    target = ProcessTarget()
