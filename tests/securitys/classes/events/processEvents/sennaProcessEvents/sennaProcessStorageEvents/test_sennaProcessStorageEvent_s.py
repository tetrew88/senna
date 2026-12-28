"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessStorageEvent
    target = SennaProcessTarget()
