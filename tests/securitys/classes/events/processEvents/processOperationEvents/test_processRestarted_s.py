"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processOperationEvents.processRestarted import *
from tests.commons.commonTargetEventTests_s import *

class Test_processRestarted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessRestarted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessRestarted
    target = ProcessTarget()
