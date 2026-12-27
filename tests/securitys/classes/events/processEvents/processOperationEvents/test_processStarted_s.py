"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processStarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_processStarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessStarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessStarted
    target = ProcessTarget()
