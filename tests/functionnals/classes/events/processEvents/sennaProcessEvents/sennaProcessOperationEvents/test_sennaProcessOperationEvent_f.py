"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessOperationEvents.sennaProcessOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessOperationEvent
    target = SennaProcessTarget()
