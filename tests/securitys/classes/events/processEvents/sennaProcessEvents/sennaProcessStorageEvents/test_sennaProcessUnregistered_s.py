"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessUnregistered
    target = SennaProcessTarget()
