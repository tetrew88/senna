"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessOperationEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessOperationEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessOperationEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessOperationEvent
    target = SennaProcessTarget()
