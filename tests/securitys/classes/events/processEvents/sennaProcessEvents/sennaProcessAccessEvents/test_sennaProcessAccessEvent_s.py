"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessAccessEvents.sennaProcessAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessAccessEvent
    target = SennaProcessTarget()
