"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processStateEvents.processStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessStateEvent
    target = ProcessTarget()
