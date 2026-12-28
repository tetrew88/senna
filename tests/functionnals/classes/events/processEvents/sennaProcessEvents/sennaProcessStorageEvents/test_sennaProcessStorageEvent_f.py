"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessStorageEvent
    target = SennaProcessTarget()
