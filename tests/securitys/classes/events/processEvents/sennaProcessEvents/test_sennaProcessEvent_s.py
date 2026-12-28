"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessEvent
    target = SennaProcessTarget()
