"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processAccessEvents.processAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessAccessEvent
    target = ProcessTarget()
