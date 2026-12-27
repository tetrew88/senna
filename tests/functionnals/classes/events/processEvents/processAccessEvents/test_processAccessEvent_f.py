"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processAccessEvents.processAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessAccessEvent
    target = ProcessTarget()
