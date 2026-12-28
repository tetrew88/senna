"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessStateEvent
    target = SennaProcessTarget()
